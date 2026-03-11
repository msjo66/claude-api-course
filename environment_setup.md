# Study를 위해 virtualenv와 uv를 활용해 project folder로 격리 시킨 환경 만드는 방법

0. pyenv, virtualenv, uv는 설치가 되어 있다고 가정. poetry를 사용하지 않는 이유는, poetry는 아래 proxy 인증서 문제 해결이 안됨.
1. ```uv init <project name> && cd <project name>```
2. ```echo 'export UV_NATIVE_TLS=1' >> ~/.zshrc && source ~/.zshrc```
3. ```uv venv```
4. ```uv pip install --python /Users/minsoojo/Workspaces/Dev/claude-api/.venv/bin/python ipykernel```
4. vs code및 shell 재시작
5. cmd + shift + P -> select interpreter -> ./venv/bin/python 선택
6. jupiter notebook 만들어서 테스트 해봄

---

## KT 네트워크 SSL 인증서 문제 해결 (APIConnectionError)

KT 네트워크(또는 KT 기업망)를 사용하는 경우, KT Corporation의 SSL 검사 프록시가 HTTPS 트래픽을 가로채고 자체 CA 인증서로 재서명한다. macOS의 curl은 시스템 키체인을 통해 이를 신뢰하지만, Python의 `certifi`는 신뢰하지 않아 `APIConnectionError: Connection error`가 발생한다.

**증상:** `client.messages.create()` 호출 시 아래 에러 발생
```
APIConnectionError: Connection error.
# 실제 원인: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

**원인:** KT Corporation Forward Trust CA가 Authority Key Identifier 확장이 없어 Python 3.13이 거부함 (macOS는 허용)

**해결 방법:**

1. `truststore` 패키지 설치:
   ```bash
   uv add truststore
   ```

2. 노트북 또는 스크립트 최상단에 추가:
   ```python
   import truststore
   truststore.inject_into_ssl()  # macOS 시스템 트러스트 스토어 사용
   ```

`truststore.inject_into_ssl()`은 Python의 SSL을 macOS 시스템 키체인 기반으로 교체하여, KT Corp CA를 포함한 모든 시스템 신뢰 인증서를 Python에서도 그대로 사용할 수 있게 한다.