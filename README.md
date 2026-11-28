# RHELサーバ監視ツール集

Red Hat Enterprise Linux（VirtualBox上の検証環境）で、サーバの稼働状況を自動で取得・記録・通知するPython製ツール集です。

## ツール一覧

- **report.py** … CPU・メモリ・ディスク使用率を取得し、Slackへ定期通知（cronで毎日19:00）
- **alert.py** … 使用率が80%を超えた項目だけをSlackへ通知（cronで毎時0分）
- **analyze.py** … 使用率をCSV（metrics.csv）に記録し、平均値・最大値を集計（cronで毎時30分）
- **summary.py** … 蓄積した記録の集計結果をSlackへ通知
- **daily.py** … 現在の値と集計を1つのメッセージにまとめてSlackへ通知

## 使用技術

- Python 3.9
- Red Hat Enterprise Linux
- cron（定期実行）
- Slack Incoming Webhook（API連携）

## 工夫した点

- 正常時は通知しない設計にして、アラートの見逃しを防いだ
- 記録（CSVへの蓄積）と集計・通知の役割を分けた
- Webhook URLは環境変数に分離し、コード内には含めていない
