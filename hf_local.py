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

from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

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
Write a python program that takes a sentence as input 
and outputs the longest word in the sentence.
Only output the python code without explanation.
A function should be named longest_word(sentence) and return the longest word.
"""

# 3. Format prompt theo chuẩn Chat Template
messages = [
    {"role": "system", "content": "You are an expert Python programming assistant."},
    {"role": "user", "content": prompt}
]
text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)

# 4. Sinh kết quả
model_inputs = tokenizer([text], return_tensors="pt").to("cuda")

print("[*] Đang giải đề trên GPU...")
t_gen_start = time.time()
with torch.no_grad():
    generated_ids = model.generate(
        **model_inputs,
        max_new_tokens=512,
        do_sample=False,
        use_cache=False,       # Tránh lỗi conv_state cache của LFM3 trên transformers 5.24
        repetition_penalty=1.05
    )
gen_time = time.time() - t_gen_start

input_len = model_inputs.input_ids.shape[1]
response_ids = generated_ids[0][input_len:]
num_tokens = len(response_ids)
output_text = tokenizer.decode(response_ids, skip_special_tokens=True)

peak_vram = torch.cuda.max_memory_allocated() / (1024 ** 2)
tok_per_sec = num_tokens / gen_time if gen_time > 0 else 0

print("\n" + "="*20 + " KẾT QUẢ " + "="*20)
print(output_text)
print("="*49)
print(f"[*] Tốc độ sinh: {num_tokens} tokens trong {gen_time:.2f}s ({tok_per_sec:.1f} tok/s)")
print(f"[*] VRAM đỉnh (Peak): {peak_vram:.1f} MiB / 4096 MiB")
