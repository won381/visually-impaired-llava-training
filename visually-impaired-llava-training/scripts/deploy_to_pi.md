# 라즈베리파이 Ollama 배포 가이드
## 설치
curl -sSL https://ollama.com/install.sh | sh
## 업로드
scp llava.gguf pi@<ip>:/home/pi/models/
## Modelfile
FROM /home/pi/models/llava.gguf
## 등록
ollama create myllava -f Modelfile
## 실행
ollama run myllava