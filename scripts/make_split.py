"""베이징 PM2.5 원본 -> 프로젝트용 train(2010~2013) / test(2014) 시간순 분할"""
import os, sys
import pandas as pd

src = sys.argv[1] if len(sys.argv) > 1 else 'data/raw/beijing_pm25_raw.csv'
out = sys.argv[2] if len(sys.argv) > 2 else 'data'
os.makedirs(out, exist_ok=True)

df = pd.read_csv(src)
df = df.rename(columns={'No': 'id', 'pm2.5': 'pm25'})

train = df[df['year'] <= 2013]
test = df[df['year'] == 2014]

train.to_csv(f'{out}/pm_train.csv', index=False)
test.drop(columns='pm25').to_csv(f'{out}/pm_test.csv', index=False)
sub = test[['id']].copy(); sub['pm25'] = 0.0
sub.to_csv(f'{out}/pm_sample_submission.csv', index=False)
test[['id', 'pm25']].to_csv(f'{out}/pm_test_answer.csv', index=False)   # 정답 (빈칸 있음 = 측정 안 된 시간)
print(train.shape, test.shape, 'test 정답 빈칸:', test['pm25'].isna().sum())
