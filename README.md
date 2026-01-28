# 🍀 로또 번호 분석기

통계 기반 로또 번호 분석 및 조합 생성 웹 애플리케이션

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)

## 🌐 데모

[여기를 클릭하여 웹사이트 방문](https://yourusername.github.io/lotto-analyzer/)

> **참고**: 위 링크에서 `yourusername`을 본인의 GitHub 사용자명으로 변경하세요.

## ✨ 주요 기능

- 📊 **통계 기반 분석**: 역대 로또 당첨 번호 패턴 시뮬레이션
- 🎲 **자동 조합 생성**: 상위 빈도 번호에서 랜덤 조합 생성
- 📈 **상세 통계**: 구간별 분포, 홀짝 비율 등 다양한 통계 정보
- 💎 **심플한 UI**: 직관적이고 깔끔한 사용자 인터페이스
- 📱 **반응형 디자인**: 모바일, 태블릿, 데스크톱 모두 지원

## 🚀 사용 방법

### 웹사이트에서 바로 사용

1. [데모 사이트](https://yourusername.github.io/lotto-analyzer/) 방문
2. 분석할 회차 수 선택 (100 / 500 / 1000회차)
3. 생성할 조합 수 입력 (1~10개)
4. "분석 시작" 버튼 클릭
5. 결과 확인 및 조합 저장

### 로컬에서 실행

```bash
# 저장소 클론
git clone https://github.com/yourusername/lotto-analyzer.git

# 디렉토리 이동
cd lotto-analyzer

# index.html 파일을 브라우저로 열기
# (또는 Live Server 등의 도구 사용)
```

## 📦 GitHub Pages 배포 방법

1. **저장소 생성**
   - GitHub에서 새 저장소 생성
   - 저장소 이름: `lotto-analyzer` (원하는 이름으로 변경 가능)

2. **파일 업로드**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/yourusername/lotto-analyzer.git
   git push -u origin main
   ```

3. **GitHub Pages 활성화**
   - 저장소 설정(Settings) → Pages
   - Source: Deploy from a branch
   - Branch: main → / (root) 선택
   - Save 클릭

4. **접속**
   - 약 1~2분 후 `https://yourusername.github.io/lotto-analyzer/` 에서 확인 가능

## 📁 프로젝트 구조

```
lotto-analyzer/
├── index.html              # 메인 웹 페이지 (단일 파일)
├── lotto_analyzer.py       # Python 실제 데이터 수집 버전
├── lotto_simulator.py      # Python 시뮬레이션 버전
└── README.md               # 프로젝트 설명서
```

## 🔧 기술 스택

- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Backend**: Python 3.x (선택사항 - 로컬 실행용)
- **Styling**: CSS Grid, Flexbox, Gradient
- **Deployment**: GitHub Pages

## 📊 Python 버전 사용법

### 시뮬레이션 버전

```bash
python lotto_simulator.py
```

### 실제 데이터 수집 버전

```bash
pip install requests beautifulsoup4
python lotto_analyzer.py
```

## ⚠️ 중요 고지사항

- 로또는 매회 **독립적인 무작위 추첨**입니다
- 과거 데이터는 미래 당첨 번호 예측에 **도움이 되지 않습니다**
- 모든 번호는 동일한 확률(1/45)을 가집니다
- 이 프로그램은 **통계 학습 및 재미 목적**입니다
- 책임감 있게 즐기시고, 여유 자금 범위 내에서만 구매하세요

## 🎯 작동 원리

1. **시뮬레이션 데이터 생성**: 선택한 회차 수만큼 무작위 번호 생성
2. **빈도 분석**: 각 번호(1~45)의 출현 빈도 계산
3. **상위 추출**: 가장 많이 나온 20개 번호 선별
4. **조합 생성**: 상위 20개 중에서 6개를 무작위로 선택
5. **통계 제공**: 구간별 분포, 홀짝 비율 등 추가 정보 표시

## 🤝 기여하기

버그 리포트, 기능 제안, Pull Request 모두 환영합니다!

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 라이선스

MIT License - 자유롭게 사용, 수정, 배포 가능합니다.

## 💬 문의 및 지원

프로젝트 관련 문의사항이나 버그 제보는 [Issues](https://github.com/yourusername/lotto-analyzer/issues)에 남겨주세요.

## ☕ 후원

이 프로젝트가 도움이 되셨다면 커피 한 잔 후원해주세요!

[카카오페이 후원하기](https://link.kakaopay.com/__/XVWZ-j_)

---

**도박 문제 상담**: 한국도박문제예방치유원 ☎ 1336

Made with ❤️ by [Your Name]
