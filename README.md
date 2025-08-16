# Building_Assessment
臺灣地區建築開發簡易評估計畫  解鑑華建築師主持

## 專案簡介
本專案主要目的為便利建築開發專業者，進行評估工作。前期計畫有三部分，第一部分為建築量體評估，第二部分為財務評估，第三部分為權力(所有權)分配評估。第一部分之建築量體評估表V1.0版已發佈，請參閱下列說明。

## 建築量體評估表V1.01版
###  功能特色
- 功能一(自動計算)：參數面板內有許多參數可選擇手動輸入或自動計算，建議使用自動計算較方便，亦可依設計方案手動輸入精確的設計值。
- 功能二(容積獎勵選擇)：危險及老舊房屋重建容積獎勵相關規定已建置與選單內，可依需求自行選擇與評估。
- 功能三(資料備份)：輸入及計算結果可按「下載CSV備份作業資料」按鈕，將資料備份，可使用「上傳備份CSV檔案」上傳按鈕，將資料還原。
- 功能四(列印)：使用瀏覽器的列印功能，列印評估表。

![建築量體評估表V1.01版](./image_Building_Assessment_Form_V1_0.jpg "建築量體評估表")

## 使用方式
- 填入基本資料：輸入或選定參數面板內的數值或字串，按「更新資料」按鈕，即可重新計算所有數據。(若有資料未輸入，可能會產生分母為零的錯誤訊息)
- 下載備份資料：請參閱上面「功能三(資料備份)」。
- 上傳備份資料：可使用「拖曳檔案」或按「上傳檔案按鈕」將備份資料還原至網頁頁面。
- 列印資料：直接使用瀏覽器的列印功能，選擇A4並調整邊界為無即可列印於一頁內。

## APP 安裝
- 免安裝：直接前往網址 https://buildingassessment-v7kxbcg8gvgxkzqdxeauxg.streamlit.app/ 使用。
- 本機安裝：請參閱下面「本機安裝作業程序」

## 歡迎其參與開發：
- 建立分支：git checkout -b 專案分支名稱/您的分支名稱
- 提交修改：git commit -m "您的分支修改簡易說明"
- 推送分支：git push origin 專案分支名稱/您的分支名稱
- 發送 Pull Request ：請參閱 GitHub 說明。

## 授權條款
這個專案採用 MIT 授權條款 - 詳見 LICENSE

## 本機安裝作業程序
1. 安裝 python (for windows)：請至網站 https://www.python.org/downloads/ 下載程式及安裝。
2. 安裝 git (for windows)：請至網站 https://git-scm.com/downloads 下載程式及安裝。
3. 使用 git 指令將專案內檔案複製至本機：git clone https://github.com/terryhsieh0116/Building_Assessment.git
4. 安裝 python 套件： pip install -r requirements.txt 或 py -m pip install -r requirements.txt
5. 執行 app : streamlit run st_BuildingAssessment_Form.py


