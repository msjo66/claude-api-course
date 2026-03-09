# https://anthropic.skilljar.com/claude-with-the-anthropic-api/

- LLM의 과정을 간단하게 말하면 (단어를 토큰화) -> (임베딩화) -> (Contextualization해서) -> 아웃풋을 생성하는 것.
    - Contextualization이라고 하면 임베딩된 토큰들을 근처에 있는 다른 토큰들과의 관계를 계산해서 그 토큰의 정확한 하나의 뜻을 찾아내는 것
    - 아웃풋에 들어 있는 것은 (최종 메세지) + (토큰사용량) + (멈춘 이유)