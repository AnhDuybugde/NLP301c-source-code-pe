import os
import time
import torch

# ==============================================================================
# CẤU HÌNH CHẾ ĐỘ OFFLINE / ONLINE
# - Đặt True : Ngắt 100% mọi request ra Internet (kể cả khi bật Wi-Fi)
# - Đặt False: Cho phép tải model nếu chưa có sẵn
# ==============================================================================
OFFLINE_MODE = True

if OFFLINE_MODE:
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"

import transformers.utils
# Tắt Triton kernel để dùng PyTorch thuần (tránh lỗi thiếu python3.12-dev / Python.h khi compile Triton)
transformers.utils.is_triton_available = lambda *args, **kwargs: False

from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    BitsAndBytesConfig,
    DynamicCache,
    RepetitionPenaltyLogitsProcessor,
)

MODEL_ID = "LiquidAI/LFM3-1.7B"

status_network = "OFFLINE (Không chạm internet, an toàn 100%)" if OFFLINE_MODE else "ONLINE"
print(f"[*] Chế độ mạng: {status_network}")
print(f"[*] Model: {MODEL_ID}")
print(f"[*] Thiết bị: CUDA (Lượng tử hóa 4-bit)")

# Cấu hình nén 4-bit qua bitsandbytes để chạy mượt trên RTX 2050 (4GB VRAM)
bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.float16
)

t0 = time.time()

# 1. Load Tokenizer & Model (LFM3 yêu cầu trust_remote_code=True)
tokenizer = AutoTokenizer.from_pretrained(
    MODEL_ID,
    trust_remote_code=True,
    local_files_only=OFFLINE_MODE
)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID,
    quantization_config=bnb_config,
    device_map="auto",
    trust_remote_code=True,
    local_files_only=OFFLINE_MODE
)

load_time = time.time() - t0
vram_allocated = torch.cuda.memory_allocated() / (1024 ** 2)
vram_reserved = torch.cuda.memory_reserved() / (1024 ** 2)
print(f"[*] Load model xong trong {load_time:.2f}s | VRAM đang dùng: {vram_allocated:.1f} MiB (Reserved: {vram_reserved:.1f} MiB)")

# 2. Nội dung đề bài / yêu cầu
prompt = """
Question 2: (2 marks)

Write a program that extracts all unique usernames mentioned in a chat message.
Rules:
- A username starts with @
- Only letters and digits are allowed after @
- The returned usernames should not include the @ symbol
- Preserve the order of appearance
- Do not include duplicates

Input: A string containing chat messages.
Desired Output: A list of usernames.

Example:
Input:"Thanks @alice for the update. Please confirm with @bob and @alice tomorrow."
Output:['alice', 'bob']

Only output the python code without explanation.
"""

# 3. Format prompt theo chuẩn Chat Template
messages = [
    {"role": "system", "content": "You are an expert Python programming assistant."},
    {"role": "user", "content": prompt}
]
text = tokenizer.apply_chat_template(
    messages, tokenize=False, add_generation_prompt=True,
    enable_thinking=False  # Tắt chế độ suy luận <think> để model trả code ngay
)

# Mở sẵn khối code để model viết code ngay (tắt thinking thôi thì nó vẫn giải thích dài dòng)
CODE_START = "```python\n"
text += CODE_START

# 4. Sinh kết quả
model_inputs = tokenizer([text], return_tensors="pt").to("cuda")

print("[*] Đang giải đề trên GPU...")
t_gen_start = time.time()
# Không dùng model.generate(): với LFM3 trên bản transformers này, generate() + cache
# cho ra văn bản rác, còn use_cache=False thì rất chậm. Tự lặp từng token chạy đúng và nhanh.
MAX_NEW_TOKENS = 1024
penalty = RepetitionPenaltyLogitsProcessor(penalty=1.05)
cache = DynamicCache(config=model.config)
generated_ids = model_inputs.input_ids
next_input = generated_ids
with torch.no_grad():
    for _ in range(MAX_NEW_TOKENS):
        logits = model(input_ids=next_input, past_key_values=cache, use_cache=True).logits[:, -1, :]
        next_input = penalty(generated_ids, logits.float()).argmax(dim=-1, keepdim=True)
        generated_ids = torch.cat([generated_ids, next_input], dim=-1)
        if next_input.item() == tokenizer.eos_token_id:
            break
        # Dừng ngay khi khối code được đóng bằng ```
        new_text = tokenizer.decode(generated_ids[0, model_inputs.input_ids.shape[1]:])
        if "\n```" in new_text:
            break
gen_time = time.time() - t_gen_start

input_len = model_inputs.input_ids.shape[1]
response_ids = generated_ids[0][input_len:]
num_tokens = len(response_ids)
output_text = tokenizer.decode(response_ids, skip_special_tokens=True)
output_text = output_text.split("\n```")[0]  # Chỉ giữ phần code

peak_vram = torch.cuda.max_memory_allocated() / (1024 ** 2)
tok_per_sec = num_tokens / gen_time if gen_time > 0 else 0

print("\n" + "="*20 + " KẾT QUẢ " + "="*20)
print(output_text)
print("="*49)
print(f"[*] Tốc độ sinh: {num_tokens} tokens trong {gen_time:.2f}s ({tok_per_sec:.1f} tok/s)")
print(f"[*] VRAM đỉnh (Peak): {peak_vram:.1f} MiB / 4096 MiB")
