# 😷 날씨만 보고 미세먼지를 예측할 수 있을까?

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hankii3/ML300/blob/main/pm25_weather_prediction.ipynb)

기계학습실습 기말 프로젝트입니다. 베이징의 2010~2014년 시간별 기상 정보(기온, 이슬점, 기압, 풍향, 풍속, 눈·비)만으로 두 가지를 예측합니다.

| 문제 | 종류 | 정답 | 평가 지표 |
|---|---|---|---|
| A | 회귀 | PM2.5 농도 (㎍/㎥) | RMSE, R² |
| B | 분류 | 한국 환경부 예보 등급 4단계 (좋음 0~15 / 보통 16~35 / 나쁨 36~75 / 매우나쁨 76+) | 정확도, macro F1 |

- 학습 데이터: 2010~2013년
- 테스트 데이터: **2014년** (과거로 미래를 예측하도록 시간순으로 나눔)

## 결과 요약 (2014년 test, Colab 실행 기준)

| 모델 | RMSE | R² |
|---|---|---|
| 평균값만 예측 | 93.5 | 0.00 |
| HistGradientBoosting, 기본 기상 정보만 | 76.8 | 0.33 |
| LinearRegression, 만든 특성 전부 | 65.2 | 0.51 |
| **HistGradientBoosting (튜닝), 만든 특성 전부** | **56.6** | **0.63** |

- 등급 분류: 정확도 0.64 (전부 '매우나쁨'으로 찍으면 0.48). **한 등급 이내로 맞힌 비율은 0.96**이에요.
- 가장 큰 개선은 **특성 만들기**에서 나왔어요. 최근 6·24·72시간 바람·습도·기압 변화, 북서풍이 멎은 뒤 지난 시간 같은 특성이에요.

---

## 🚀 실행 방법 (Google Colab 기준)

### 방법 1. 링크로 바로 열기 (추천)

1. 아래 링크를 누르면 Colab에서 노트북이 바로 열립니다 (Google 로그인 필요).
   👉 https://colab.research.google.com/github/hankii3/ML300/blob/main/pm25_weather_prediction.ipynb
   - 링크가 안 열리면: Colab에서 **파일 → 노트 열기 → GitHub 탭**을 누르고, `hankii3/ML300`을 입력한 뒤 `pm25_weather_prediction.ipynb`를 선택합니다.
2. **런타임 → 모두 실행** (`Ctrl+F9`)을 누릅니다.
   - 첫 코드 셀이 이 저장소(`https://github.com/hankii3/ML300.git`)를 `git clone` 해서 `ML300/data/` 폴더의 CSV를 자동으로 불러옵니다.
   - **파일을 따로 업로드할 필요가 없습니다.**
   - "GitHub에서 로드한 노트북입니다" 경고가 뜨면 **무시하고 계속**을 누릅니다.
3. 전체 실행에는 Colab 기본 CPU로 약 3~5분 걸립니다.

### 방법 2. CSV를 직접 올려서 실행

1. 이 저장소에서 **Code → Download ZIP**으로 받아 압축을 풉니다.
2. Colab에서 **파일 → 노트 업로드**로 `pm25_weather_prediction.ipynb`를 엽니다.
3. 왼쪽 📁 폴더 아이콘을 누르고, `data/` 폴더의 CSV 4개를 `/content/`에 그대로 올립니다.
   - `pm_train.csv`
   - `pm_test.csv`
   - `pm_sample_submission.csv`
   - `pm_test_answer.csv`
4. **런타임 → 모두 실행**을 누릅니다.

> 추가 설치 패키지는 없습니다 (pandas, numpy, scikit-learn, matplotlib, seaborn = Colab 기본).
> 그래프 글자는 Colab에서 한글이 깨지지 않도록 영어로 표기했습니다.

### 실행 결과물

노트북을 끝까지 실행하면 작업 폴더에 아래 두 파일이 만들어집니다. 미리 실행한 결과는 `results/` 폴더에 있습니다.

- `answer_pm25_reg.csv` : 문제 A 예측값 (`id, pm25`)
- `answer_pm25_grade.csv` : 문제 B 예측값 (`id, grade`, 0=좋음 ~ 3=매우나쁨)

---

## 📁 폴더 구조

```
ML300/
├── pm25_weather_prediction.ipynb   # 메인 노트북 (문제 정의 → EDA → 특성 만들기 → 회귀 → 분류 → 결론)
├── README.md
├── data/
│   ├── pm_train.csv                # 2010~2013년 35,064행 (정답 pm25 포함, 빈칸 1,968개)
│   ├── pm_test.csv                 # 2014년 8,760행 (정답 없음)
│   ├── pm_sample_submission.csv    # 제출 양식 (id, pm25)
│   ├── pm_test_answer.csv          # 2014년 정답 — 최종 평가에만 사용
│   └── raw/
│       ├── beijing_pm25_raw.csv    # 원본 (UCI Beijing PM2.5, 43,824행)
│       └── beijing_pm25_raw.names  # 원본 설명
├── scripts/
│   └── make_split.py               # 원본 → train/test 분할 (재현용)
└── results/
    ├── answer_pm25_reg.csv
    └── answer_pm25_grade.csv
```

전체 용량은 약 6MB입니다 (25MB 미만).

## 📊 데이터 출처

- **원본**: UCI Machine Learning Repository, *Beijing PM2.5 Data* (Liang et al., 2015). 베이징 미국대사관 PM2.5 측정값과 베이징 수도공항 기상 관측값을 합친 데이터예요.
- **이 저장소의 원본 파일**은 [jbrownlee/Datasets](https://github.com/jbrownlee/Datasets)에 올라와 있는 같은 데이터의 사본(`pollution.csv`)이에요.
- **바꾼 점**: 열 이름 2개만 바꿨어요 (`No`→`id`, `pm2.5`→`pm25`). 2013년까지는 train, 2014년은 test로 나눴어요.

## 🔧 해결 과정 요약

1. **EDA**
   - 북서풍이 불면 미세먼지가 낮고, 바람이 고요하거나 습하면 높아요.
   - 관계가 직선이 아니에요.
   - 시간 데이터를 무작위로 섞어 검증하면 점수가 부풀려지는 함정을 확인했어요 (R² 0.60 대 0.42). 그래서 **연도별 검증**(2010→2011, 2010~11→2012, 2010~12→2013)을 썼어요.
2. **전처리**
   - 정답 빈 행은 삭제했어요.
   - 풍향은 원-핫 인코딩, 시각과 날짜는 sin·cos 원형 인코딩으로 바꿨어요.
3. **특성 만들기**
   - train과 test의 **기상 열만** 시간순으로 이어 붙였어요 (정답은 붙이지 않음).
   - 그다음 rolling과 diff로 특성 22개를 추가했어요: 최근 h시간 바람 비율, 기압 변화, 이슬점 평균, 비 온 시간, 북서풍 이후 경과 시간, 상대습도 등.
4. **회귀**
   - 특성 묶음 4단계 × 모델 3개(LinearRegression, RandomForest, HistGradientBoosting)를 비교했어요.
   - 학습 기간이 길수록 트리 모델이 유리해지는 것을 확인했어요.
   - GridSearchCV로 튜닝하고, 2014년으로 최종 평가했어요.
5. **분류**
   - 분류 모델 3개와 '회귀 결과를 등급으로 자르기'를 비교했어요.
   - 최종 모델은 `class_weight='balanced'`를 준 HistGradientBoostingClassifier예요.
