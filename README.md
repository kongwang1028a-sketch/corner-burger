# 街角速食店

網頁版 3D 速食店模擬器：備料、開店、接單、做餐、送餐、打掃、關店，升級後可以雇用員工，還能到對手店裡視察或搗亂。

線上玩：https://kongwang1028a-sketch.github.io/corner-burger/

開發版（試新功能，存檔和正式版分開）：https://kongwang1028a-sketch.github.io/corner-burger/dev/

## 檔案

- `index.html`：遊戲本體（由 `src` 產生，請不要直接改）
- `src/index2d.html`：遊戲規則、介面與 2D 畫面
- `src/w3.js`：3D 場景、料理台與備料小遊戲
- `src/sound.js`：音效與背景音樂（即時合成，沒有音檔）
- `src/xmas.py`：聖誕造型（換裝、佈置、限定餐點），建置時套上去
- `src/cards_data.js`、`src/mech.js`、`src/cards_ui.js`、`src/cards.py`：原創聯名卡《星燼機兵》的 50 張卡片資料、機體繪製、發卡與圖鑑
- `src/replies.js`、`src/replies.py`：店家回覆評論的句子，依評論主題分類
- `src/cshop.js`、`src/cshop.py`：星塵卡牌店（買賣、殺價、信賴度、歷史價格）
- `src/build.py`：把上面的檔案組成 `index.html`
- `lib/three.min.js`：three.js r160（MIT 授權）

## 修改後重新產生

    python3 src/build.py
    python3 src/build_dev.py   # 開發版
