# Exce×VBA×Python で広告レポートを業務効率化、メール自動化(Portfolio)



## 概要
Power Query / ピボット / 関数 / VBA で広告データを集計し、Python で **PDFの追加フォルダ監視 → メール送信** まで自動化する最小構成のポートフォリオです。  
Google 広告に加えて **Meta / Yahoo** のサンプルに対応した **マルチプラットフォーム**仕様。




## できることや詳細
**Advertising-Performance-Analysis.xlsm**はCSVからのコピーペーストからのマルチプラットフォームに対応した関数PIVOTテーブル、PIVOTグラフやPOWERQUERYで情報の整理を行っています。


**Multi-Platform Analysis.xlsm** では、関数とVBAを中心の構成です。CSVからのコピーペーストを元に、業務効率化を設定しております。KPIの表示、グラフによる可視化、Checklist搭載、PDF化を行えます。


（詳細についてはDOCSのMulti-Platform-Analysis-Instruction-Manualをご参照ください）


**docs:** xlsmを見れない方向けにPIVOTテーブル＋PIVOTグラフのシートPDF、Multi-Platform Analysis.xlsmのKPI可視化シート、ChecklistPDFなど設置しております。

**script:** PythonによるPDFファイルフォルダー監視、メール自動送信を行うスクリプトファイル。Gmailで活用できるダミーconfig.jsonを設置しております。

**sample:** 生成AIに作成させた架空の広告データです。こちらを元に実務を想定して、業務効率化や自動化スクリプトやBOOK作成しました。