# quiz_feed
陣取りクイズバトル用の問題フィード。`quiz.csv` を毎日0時(JST)に自動更新します。
形式: ジャンル,問題,正解,誤答1,誤答2,誤答3 (ジャンル名は genres.txt と一致)。`python3 validate.py quiz.csv` で検証。
