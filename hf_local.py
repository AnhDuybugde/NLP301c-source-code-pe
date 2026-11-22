import os
import torch

# ==============================================================================
# CẤU HÌNH CHẾ ĐỘ OFFLINE / ONLINE
# - Đặt True : Ngắt 100% mọi request ra Internet (kể cả khi bật Wi-Fi)
# - Đặt False: Cho phép tải model nếu chưa có sẵn
# Model đã được tải về máy thành công, nên mặc định bật True để bảo mật tối đa.
# ==============================================================================
OFFLINE_MODE = True

if OFFLINE_MODE:
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"

from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

MODEL_ID = "Qwen/Qwen2.5-Coder-1.5B-Instruct"

status_network = "OFFLINE (Không chạm internet, an toàn 100%)" if OFFLINE_MODE else "ONLINE"
print(f"[*] Chế độ mạng: {status_network}")
print(f"[*] Thiết bị: CUDA (Lượng tử hóa 4-bit, siêu nhẹ ~1.2GB VRAM)")

# Cấu hình nén 4-bit qua bitsandbytes để chạy mượt trên RTX 2050 (4GB VRAM)
bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.float16
)

# 1. Load Tokenizer & Model
tokenizer = AutoTokenizer.from_pretrained(
    MODEL_ID,
    local_files_only=OFFLINE_MODE
)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID,
    quantization_config=bnb_config,
    device_map="auto",
    local_files_only=OFFLINE_MODE
)

# 2. Nội dung đề bài / yêu cầu
prompt = """
Write a python program that takes a sentence as input 
and outputs the longest word in the sentence.
Only output the python code without explanation.
a function should be named longest_word(sentence) and return the longest word.
"""

# 3. Format prompt theo chuẩn Chat Template của Qwen
messages = [
    {"role": "system", "content": "You are an expert Python programming assistant."},
    {"role": "user", "content": prompt}
]
text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)

# 4. Sinh kết quả
model_inputs = tokenizer([text], return_tensors="pt").to("cuda")

print("[*] Đang giải đề trên GPU...")
with torch.no_grad():
    generated_ids = model.generate(
        **model_inputs,
        max_new_tokens=512,
        do_sample=False,       # Giải code chính xác nhất
        repetition_penalty=1.05
    )

input_len = model_inputs.input_ids.shape[1]
response_ids = generated_ids[0][input_len:]
output_text = tokenizer.decode(response_ids, skip_special_tokens=True)

print("\n" + "="*20 + " KẾT QUẢ " + "="*20)
print(output_text)
print("="*49)
