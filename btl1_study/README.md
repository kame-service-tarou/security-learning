# Blue Team Level 1 (BTL1) 完全攻略・受験準備ガイド

> **基本情報技術者試験（FE）の次ステップとして BTL1 を最安・最短・高確率で合格（あわよくば Gold Coin 獲得）するための実践ガイド**
>
> 最終調査日：2026年12月31日（Centri 公式サポート規約・Black Friday 2026 規約・国内外の合格体験記・Reddit/ブログ等の複数一次情報をもとに整理）

---

## 目次

1. [BTL1 とは？（2026年最新動向・Centri リブランド情報）](#1-btl1-とは2026年最新動向centri-リブランド情報)
2. [【最重要】価格・学割・セール時期と「一番お得な買い方」](#2-最重要価格学割セール時期と一番お得な買い方)
3. [試験を受けるうえで知っておくべき全ルール・注意点](#3-試験を受けるうえで知っておくべき全ルール注意点)
4. [勉強面で必要なこと：基本情報（FE）から BTL1 へのロードマップ](#4-勉強面で必要なこと基本情報feから-btl1-へのロードマップ)
5. [BTL1 の 6 ドメイン詳細・出題比重・必須ツール一覧](#5-btl1-の-6-ドメイン詳細出題比重必須ツール一覧)
6. [ウェブ上の合格者・不合格者データから導く「どうすれば受かるか」](#6-ウェブ上の合格者不合格者データから導くどうすれば受かるか)
7. [24時間実技試験のタイムマネジメント＆当日チェックリスト](#7-24時間実技試験のタイムマネジメント当日チェックリスト)
8. [購入前〜受験完了までのモデルスケジュール](#8-購入前受験完了までのモデルスケジュール)
9. [参考ソース一覧](#9-参考ソース一覧)

---

## 1. BTL1 とは？（2026年最新動向・Centri リブランド情報）

**Blue Team Level 1（BTL1）** は、イギリスのセキュリティ教育機関 **Centri（旧名：Security Blue Team / 法人名：Security Team Training Ltd）** が提供する、防御側（ブルーチーム／SOC／インシデントレスポンス）向けの **100%実技（ハンズオン）認定資格** です。

- **特徴**: 暗記型の選択式試験ではなく、ブラウザ上で侵害された企業ネットワーク環境に入り、実務ツール（Splunk、Autopsy、Wireshark、DeepBlueCLI 等）を駆使して **24時間かけてサイバーインシデントを調査し、20問のタスクに解答する実践試験** です。
- **対象レベル**: 公式推奨は「実務経験 0〜2年（学生・IT職・初級セキュリティアナリスト）」。前提資格は不要です。
- **【2026年最新】社名・ドメイン変更に注意**:
  - 旧 **Security Blue Team**（`securityblue.team`）は **2026年6月1日より「Centri」（`centri.org` / `elearning.centri.org`）へリブランド** されました。
  - 旧URLは自動で新ドメインへリダイレクトされます。会社・運営体制・BTL1のコース内容・試験内容・練習プラットフォーム **Blue Team Labs Online（BTLO）** はすべてそのまま維持されており、2026年6月1日以降に発行される証明書には **Centri** の名称が記載されます。

---

## 2. 【最重要】価格・学割・セール時期と「一番お得な買い方」

### 2-1. 定価と日本円換算の目安

| 項目 | 金額（GBP） | 日本円目安（1 GBP ≒ 206.2円換算） | 備考 |
| --- | --- | --- | --- |
| **定価（通常価格）** | **£399.00** | **約 82,300円**（手数料込 約8.3万〜8.6万円） | 教材4ヶ月＋ラボ100h＋試験2回分＋合格リワード込 |
| **学割（10% OFF）** | **£359.10** | **約 74,050円**（手数料込 約7.5万〜7.8万円） | **約 8,200円お得**（通年いつでも利用可能） |
| **Black Friday 2026 実績** | **£359.10** | **約 74,050円 ＋ BTLO 1ヶ月無料（£15相当）** | 割引額は学割と同じ10% OFF＋約3,100円分のラボ特典 |
| （参考）学習期間 31日延長 | £100.00 | 約 20,600円 | 学割対象（延長は原則1回まで／試験期限は延びない） |
| （参考）学習期間 62日延長 | £150.00 | 約 30,900円 | 同上 |
| （参考）3回目再受験（申請制） | £100.00 | 約 20,600円 | 付属の2回を両方落とした場合のみ個別審査で申請可能 |

> ※為替レートは 2026年12月末時点（1 GBP ≒ 206.22円、2026年12月平均 約207.7円）で算出。Stripe の現地通貨自動換算スプレッドやクレジットカードの海外事務手数料（通常 1.6〜3.85% 程度）により実請求額は変動します。

---

### 2-2. ⚠️ 最重要事実：「学割」と「セール」は併用できない！

公式サポート規約（[Centri Support: Discounts](https://support.centri.org/hc/en-gb/articles/11802106331164-Discounts)）および Black Friday 2026 利用規約（[Centri Black Friday 2026 T&C](https://centri.org/black-friday-terms-conditions)）に、以下が明確に定められています。

> **「明示的な記載がない限り、プロモーション割引（セール）は、学割・軍人割引・卒業生割引と併用できない（cannot be combined）。」**

つまり、**「ブラックフライデーの10%オフに学割10%オフを重ねて20%オフにする」といった二重適用は不可** です。この前提を踏まえて、購入時期を戦略的に選ぶ必要があります。

---

### 2-3. 過去のセール実績と傾向

Centri（旧SBT）は不定期プロモーションを除き、**毎年11月末〜12月初旬の Black Friday / Cyber Monday** が年間最大のセール期間です（公式 X / LinkedIn / Instagram / Discord で告知）。

| 年 | 実施期間・概要 | BTL1 単体のセール内容 | 補足 |
| --- | --- | --- | --- |
| **2023年** | Black Friday | 割引なし〜BTLO バウチャー付属のみ | 日本人受験者ブログにて「値下げは少なく BTLO 付属が中心だった」との報告あり |
| **2024年** | 11月末〜12月初旬 | **10% OFF（£359.10）＋ BTLO PRO 1ヶ月無料** | 学割と同じ割引率＋£15相当のラボ特典 |
| **2025年** | 11月末 | 一部受験者レビューで 20% OFF との報告あり | 年によって割引幅・特典構成が変動する |
| **2026年** | 11月27日 10:00 UTC 〜 12月4日 23:59 UTC | **10% OFF（£359.10）＋ BTLO PRO 1ヶ月無料（£15相当）** | BTL2 / CSOM は 40% OFF。なお攻撃側入門 **CPTA との2資格セット（Multi-Skill Bundle）** は終盤48時間で **£478.80（40% OFF）** まで大幅値下げされた |

---

### 2-4. 結論：学生にとって一番コスパが良い購入戦略

1. **FE合格後、11月末（Black Friday）まで半年以上ある場合（例：冬〜夏）**
   - **無理に Black Friday を待たず、学割（10% OFF / £359.10）で購入するのが最も合理的** です。
   - 理由：直近（2024年・2026年）の BTL1 単体セールは学割と同じ **10% OFF** で、差額は BTLO PRO 1ヶ月分（£15 ≒ 約3,100円）のみ。約3,100円のために半年以上待つ機会損失や為替変動リスクを考えると、学習意欲が高いタイミングで学割購入する方がリターンが大きいです。
2. **購入予定が 10月〜11月 に近い場合**
   - **11月末の Black Friday セールを待つ価値が高い** です（10% OFF＋BTLO PRO 1ヶ月無料、年によってはそれ以上の割引や CPTA との格安バンドルが出る可能性あり）。
   - さらに Centri には **Pre-Access（Buy now, start later）** があるため、**セール時に購入だけ済ませておき、大学のテストや FE が終わったタイミングで「Start」を押して4ヶ月間のカウントを開始する** ことができます。
   - **⚠️ 落とし穴**: Black Friday 特典の **「BTLO PRO 1ヶ月無料」だけは購入日から即カウント開始** されます（2026年規約 Section 6）。BTL1 本体の開始を後ろ倒しにする場合、購入直後の1ヶ月で BTLO だけ先に予習として使い切る計画にしましょう。
3. **学割を適用する具体的な手順（日本の大学・専門学校生向け）**
   - **必ず購入前に認証を完了させること！**（購入後の遡及適用・差額返金は一切不可）
   - 手順：
     1. [elearning.centri.org](https://elearning.centri.org/home) でアカウントを作成（可能なら学校のメールアドレスを紐付け）。
     2. 日本の `.ac.jp` ドメイン等で自動認識されずチェックアウト画面で 10% OFF にならない場合は、**購入ボタンを押す前に** [Centri Support](https://support.centri.org/hc/en-gb/requests/new) からサポートチケットを起票する。
     3. チケット件名を **`Validate Student Status`** にする。
     4. 以下の **3点が明記された証明書類**（学生証・入学許可証・在学証明書など）を添付して提出する。
        - **氏名（フルネーム）**
        - **大学・教育機関名**
        - **現在の学年度における有効性（有効期限や発行年度）**
        - ※日本語のみの学生証で通らない場合に備え、英語表記のある学生証や大学発行の英文在学証明書を用意しておくと手動審査がスムーズです。
     5. 認証完了の連絡後、チェックアウト画面が **£359.10（10% OFF）** になっていることを確認してから決済する。
4. **決済・返金まわりの節約＆防衛ワザ**
   - 決済手段は **クレジットカード / デビットカード（Stripe経由）のみ**（PayPal・暗号資産・個人銀行振込は不可）。海外事務手数料や為替スプレッドが低いカードを選ぶと数千円節約できます。
   - **返金ルール**: 購入後でも **「Start Certification」ボタンをクリックする前であれば全額返金が可能** です（サポートチケットで申請、処理目安 5〜10営業日）。一度「Start Certification」を押すと、進捗 0% でも返金不可になります。

---

## 3. 試験を受けるうえで知っておくべき全ルール・注意点

### 3-1. 試験の基本スペック一覧

| 項目 | 公式ルール・仕様（2026年時点） |
| --- | --- |
| **試験時間** | **連続 24時間**（途中の一時停止・ポーズ不可） |
| **試験形式** | ブラウザ完結（Web VNC）の完全実技試験。侵害された企業環境を調査し **20問のタスクベース一問一答** に解答（※かつて存在したレポート提出要件は廃止済み） |
| **試験監督** | **なし（Unproctored）**。Webカメラ・マイク・本人確認面談なし。自宅から好きなタイミングで開始可能（開始リクエスト後 5〜10分程度で起動） |
| **参照ルール** | **オープンブック・オープンインターネット**（自分のメモ、コース教材、検索エンジン、VirusTotal、MITRE ATT&CK 等の参照OK） |
| **合格ライン** | **70% 以上（14 / 20問）で合格**（Silver Challenge Coin 獲得） |
| **Gold Coin 条件** | **初回受験で 90% 以上（18 / 20問）** を達成（2回目受験で90%以上を取っても Gold 対象外） |
| **公式合格率目安** | 初回合格率：平均約 70% ／ 無料リテイク含めた最終合格率：99%以上（Centri 公式FAQ） |
| **教材アクセス期間** | 開始（Startクリック）から **4ヶ月間（124日間）** ＋ ブラウザラボ **100時間分**（平均使用時間は 10〜30時間。放置しても6時間で自動停止） |
| **試験有効期間** | 開始から **12ヶ月間**（4ヶ月後に教材が見られなくなっても受験自体は可能。ただし教材を参照できる **4ヶ月以内の初回受験を強く推奨**） |
| **Last Minute Rule** | 12ヶ月期限の数分前に試験を開始した場合でも、開始さえすれば丸々24時間受験可能 |
| **リテイク（再受験）** | **計2回分が標準付属**。1回目不合格時は **10日間の強制クールダウン**（短縮不可）あり → **期限の11日以上前には1回目を受けること！** 3回目は個別申請で £100 |
| **採点と結果通知** | 提出直後に **即時自動採点** され、合否スコアと不正解問題へのフィードバック（ヒント）が表示される |
| **手動再採点（異議申立）** | 結果受領後 **5営業日以内** に `Training Exam` タブから申請可能（審査目安：**10営業日**＝土日・英国祝日除く）。**点数が上がることはあっても下がることは絶対にない** |
| **資格の有効期限** | **生涯有効（Lifetime）**。更新料・CPE義務ともに不要 |
| **合格リワード** | デジタルPDF証明書、Credly デジタルバッジ、BTLO バッジ＆称号、印刷証明書、ステッカー、金属製チャレンジコイン（Silver または Gold） |

---

### 3-2. ⛔ 絶対に守るべき禁止事項（Exam Integrity Policy & NDA）

監視なしのオンライン試験だからこそ、Centri は **極めて厳格な不正検知とペナルティ** を敷いています（[Exam Integrity Policy](https://support.centri.org/hc/en-gb/articles/27767888402972-Exam-Integrity-Policy)）。

- **生成AI・LLM の使用は完全禁止**:
  - **ChatGPT、Claude、Gemini、Copilot などの AI アシスタントを試験中に使うことは厳禁** です（クエリ作成の相談やログ解釈の補助も含む）。
  - ※普段の **事前学習（試験外）** で概念理解やエラー解説に AI を使うことは公式に容認されています。
- **スクリーンショット・画面録画・問題内容のキャプチャ禁止**:
  - 古い受験者ブログの中には「調査メモにスクショを貼った」と書く記事もありますが、**現行の公式 Exam Integrity Policy では *"Recording, screenshotting, or otherwise capturing exam content in any format"* が明確に禁止** されています。
  - 試験中のメモは **テキスト（タイムスタンプ・IOC・コマンド結果の抜粋・自身の考察）でローカルに記録** し、試験終了後も問題・シナリオ・解答をブログ・SNS・Discord・GitHub 等に一切漏洩させないこと（NDA は試験終了後も永久に有効）。
- **他者からの支援・共有禁止**:
  - リアルタイム相談、他人が作った問題対策資料の流用、アカウント共有は厳禁。
- **違反時のペナルティ**:
  - 監視・パターン解析等で違反が認定されると、**今回だけでなく過去に取得した Centri 全資格・Credly バッジの即時剥奪、永久アカウントBAN、返金なし** となります。

---

### 3-3. 日本人受験者がハマりやすい技術的・環境面の注意点 6選

公式サポート仕様と日本人合格者の実体験から判明した「知らないと事故る落とし穴」です。

1. **日本語表示は「教材ページのみ」、ラボと試験は「完全英語」**
   - eLearning プラットフォームは **日本語（JA）を含む9言語表示＋音声読み上げ（beta）** に対応しています。
   - しかし、**ラボ環境・試験環境・設問文は英語のみ** です。日本語切替は理論理解の補助にとどめ、用語や設問の読解は必ず英語モードでも確認しましょう。
2. **⚠️ クリップボードの「100文字制限」の罠**
   - 公式仕様として、ラボ／試験VMとの **クリップボード連携は 100文字上限** に制限されています。
   - **実際に日本の 100点合格者も「回答をコピペした際に途中で切れていたのを見直しで気づいて修正した」** と報告しています。長い Splunk クエリは分割入力・手打ちし、回答欄に貼り付けた文字列は **先頭から末尾まで欠けがないか必ず目視確認** してください。
3. **VM 内のインターネット接続は意図的に遮断されている**
   - マルウェア／フィッシング調査用の隔離環境のため、試験VM内から外部サイトへは接続できません。VirusTotal・MITRE ATT&CK・URLHaus・Google検索などは **自分のPC側（ホストブラウザ）** で開いて調べます。
4. **IPアドレス変更厳禁（`We Couldn't Connect You` エラー）**
   - ラボ起動時のIPアドレスと接続元IPが変わるとセッションが切断されます。試験中の **VPNのON/OFF切替、Wi-Fi／テザリング切替、カフェ等への移動は厳禁** です。
5. **日本からのレイテンシ（ping）対策**
   - ラボサーバー拠点（London / California / Sydney / Mumbai）は日本から物理距離があり、80〜110ms 程度の遅延や Web VNC の一時フリーズが起きることが日本人合格者から報告されています。**光回線＋有線LAN** の安定環境で受験し、遅延が起きても焦らず操作しましょう。
   - また、ラボ起動には平均 3〜10分 かかることがあります。読み込み中に閉じたりリロードを連打するとさらに遅くなるため、静かに待つのが鉄則です。
6. **物理リワード（コイン・証明書）の請求タイミングと海外発送**
   - 手動再採点（Manual Review）を申請する場合、**物理リワードの請求は再採点結果が出るまで待つ** こと（例：85% → 90%以上に上がると Silver から Gold Coin へ昇格するため）。
   - 英国から追跡付きで発送され、日本到着まで 1〜4ヶ月程度かかります。通関申告額は £3.79（重量 85g）の無料ギフト扱いですが、万一関税・通関手数料が発生した場合は自己負担です。また、追跡番号と一致しない「関税支払い請求フィッシング」にも注意するよう公式が警告しています。

---

## 4. 勉強面で必要なこと：基本情報（FE）から BTL1 へのロードマップ

### 4-1. 基本情報技術者試験（FE）で得られる土台 vs BTL1 とのギャップ

基本情報技術者試験（FE）を先に取得する計画は **非常に理にかなっています**。一方で、FEは「概念・知識の選択式」、BTL1は「実機ログ・証拠ファイルをツールで追う実技」であるため、以下のギャップを意識して埋める必要があります。

| 分野 | FE（基本情報）で身につく土台 | BTL1 で新たに求められる実践力（ギャップ） | 優先度 |
| --- | --- | --- | --- |
| **ネットワーク** | OSI参照モデル、TCP/IP、IP/サブネット、DNS/HTTP/SMTP、FW/IDS/IPS、DMZ | **Wireshark** で `.pcap` を開き、不審通信・HTTPペイロード・ファイル抽出・C2通信を特定する力 | ★★★ |
| **セキュリティ基礎** | CIA三要素、暗号・ハッシュ・PKI、AAA、主要攻撃（フィッシング/SQLi/XSS/マルウェア等） | 攻撃の痕跡（IOC）を実際のログやファイルから見つけ、**MITRE ATT&CK** にマッピングする力 | ★★★ |
| **OS・システム** | プロセス・メモリ・ファイルシステムの基礎理論 | **Windows 内部構造・Active Directory・Windows イベントログ（Event ID / Sysmon）・PowerShell・Linux コマンドライン** の実務調査 | ★★★ |
| **ログ分析（SIEM）** | （FEではほぼ概念のみ） | **Splunk（SPLクエリ）** を使った大量ログの絞り込み・集計・時系列相関分析（**最難関**） | ★★★ |
| **フォレンジック** | （FEではほぼ扱わない） | **Autopsy / DeepBlueCLI / KAPE / FTK Imager / Volatility / CyberChef** によるディスク・メモリ・ブラウザ・証跡解析 | ★★★ |
| **メール・脅威情報** | SMTP/SPF/DKIM/DMARC の用語知識 | 生のメールヘッダ（`.eml`）読解、添付ファイル（PDF/マクロ/JS等）の静的調査、VirusTotal / URLHaus / MISP の活用 | ★★★ |
| **英語読解** | 日本語試験 | 英語の設問文・ログメッセージ・攻撃レポートを正確に読む力（特に微妙な設問のニュアンス把握） | ★★☆ |

> **💡 このリポジトリの既存学習の強み**
> すでに `linux_study` / `overthewire` / `ctf` / `rev_study` 等で Linux CLI やバイナリ・CTF 的な調査思考に触れている経験は、BTL1 の Linux 調査・スクリプト読解（JavaScript / PowerShell 等）・未知の証拠ファイルから手がかりを辿る嗅覚にダイレクトに活きます！あとは **Windows（AD・イベントログ）＋ Splunk ＋ フォレンジックツール** を重点補強すれば一気に合格圏に入ります。

---

### 4-2. BTL1 購入前（無料〜格安）にやっておくべき事前準備リソース

BTL1 の教材アクセスは **4ヶ月間（124日間）** と期限があるため、**購入前（または「Start」を押す前）に無料・格安プラットフォームで基礎を固めておく** と、4ヶ月をフルに実戦演習へ使えて圧倒的に楽になります。

#### ① Centri 公式の無料コンテンツ（最優先・0円）
[elearning.centri.org](https://elearning.centri.org/home/courses/free-courses) に無料登録するだけで受講でき、修了証も発行されます。
- **[Blue Team Level 1 Demo](https://elearning.centri.org/home/courses/free-courses/blue-team-level-1-demo)**（約1時間）：まずこれを触り、画面UI・英語レベル・ラボの遅延具合（ping）を体感する。
- **Blue Team Junior Analyst (BTJA) Pathway Bundle**（無料6コース）：
  1. Introduction to Threat Hunting
  2. Introduction to Vulnerability Management
  3. Introduction to Digital Forensics
  4. Introduction to OSINT
  5. Introduction to Network Analysis
  6. Introduction to Dark Web Operations
- **基礎コマンド補強（無料）**：`Introduction to PowerShell`（Windows調査に超重要）、`Introduction to Bash`、`Introduction to Python`、`Introduction to Virtual Machines`

#### ② TryHackMe（Splunk & Wireshark の最強補強・学割あり）
海外の BTL1 合格者レビュー（Reddit / 個人ブログ）で **圧倒的に推奨度が高い** のが TryHackMe の以下のルームです。
- **Splunk 集中強化（最優先）**:
  - `Splunk: Basics`
  - `Splunk: Exploring SPL`
  - `Investigating with Splunk`
  - `Incident Handling with Splunk`
- **Wireshark / PCAP 強化**: Wireshark 関連ルーム（Basics / Packet Operations / Traffic Analysis）
- **総合基礎**: `SOC Level 1` パス（BTL1 の出題領域と大きく重複）

#### ③ Blue Team Labs Online（BTLO）— Centri 公式の実践ラボ
BTL1 と同じ Centri が運営する防御専門演習場（[blueteamlabs.online](https://blueteamlabs.online/)）。**Challenges は無料**、ブラウザ上で環境が立ち上がる **Investigations は PRO（£15/月、または Black Friday 特典の1ヶ月無料枠）** でプレイ可能です。

国内外の BTL1 合格者が「本番対策に直結した」と名指しで推奨している定番ラボ：
| 分野 | 合格者おすすめの BTLO ラボ / チャレンジ |
| --- | --- |
| **SIEM / Splunk** | `Splunk IT` / `Drilldown` / `MIDDLEMAYHEM` / `DOMAINNANCE` |
| **Phishing Analysis** | `Deep Phish` / `BEC-KY` / `Phishing Analysis` / `Phishing Analysis 2` |
| **Wireshark / PCAP** | `PIGGY` / `Print` |
| **Digital Forensics / Autopsy** | `Sukana` / `Countdown` / `Sticky Situation` |
| **Threat Intelligence / ATT&CK** | `ATT&CK` / `ATTACKS` / `Foxy` |
| **Windows ログ / DeepBlueCLI** | BTLO 内の DeepBlueCLI 関連ラボ |

#### ④ その他、国内外の Gold Coin 合格者が高評価した無料・定番教材
- **Autopsy 8-Hour Online Training**（公式無料オンライン講座）：日本の Gold Coin 合格者も完走を推奨。コース内容以上の Autopsy 操作が自然に身につく。
- **LetsDefend**（[letsdefend.io](https://letsdefend.io/)）：SOC のアラート監視・フィッシングメール判定・マルウェア初動を疑似体験できる（無料枠あり／学生メールで 50% 学割）。フィッシングの定番手口や悪性ファイル形式の勘所が養える。
- **CyberDefenders**（[cyberdefenders.org](https://cyberdefenders.org/)）：過去の Blue Team CTF（DFIR / PCAP / PDF 解析など）で実戦的な調査力を鍛えられる。

---

## 5. BTL1 の 6 ドメイン詳細・出題比重・必須ツール一覧

BTL1 コースは全 **6ドメイン＋試験対策セクション**（330以上のレッスン、動画、32クイズ、23〜24のブラウザラボ）で構成されています。公式の完了目安は 30〜50時間ですが、実際の未経験〜初級合格者は **総計 60〜150時間（1.5〜3ヶ月）** かけてじっくり仕上げるケースが多いです。

| # | ドメイン | 主な学習内容 | 試験での重要度 | 重点習得ツール・技術 |
| --- | --- | --- | --- | --- |
| **1** | **Security Fundamentals** | ブルーチームの役割、ソフトスキル、ネットワーク基礎、セキュリティ制御（EDR/AV/FW/IDS）、リスク管理、**Active Directory**（0ラボ） | ★☆☆（基礎前提） | OSIモデル、AD構造、防御アーキテクチャ（※FE合格後なら短時間で通過可能。ADは丁寧に） |
| **2** | **Phishing Analysis** | メールの仕組み・生ヘッダ解析、フィッシング分類、IOC/アーティファクト抽出、URL・添付ファイルの安全な調査、防御対応 | ★★★（高・起点になりやすい） | **PhishTool**、**CyberChef**、**VirusTotal**、URLHaus、DomainTools、URL2PNG、WannaBrowser、Hybrid Analysis / ANY.RUN |
| **3** | **Threat Intelligence** | 戦略・運用・戦術インテリジェンス、脅威アクター/APT、Pyramid of Pain、Cyber Kill Chain、IOC管理・共有 | ★★☆（中） | **MITRE ATT&CK**（Tactic / Technique の正確な特定）、**MISP**、**OpenCTI**、OSINT |
| **4** | **Digital Forensics** | 証拠保全（Chain of Custody）、ファイルシステム、ファイルカービング、Windows/Linuxアーティファクト、メモリ・ディスク解析（最重量ドメイン） | ★★★（高） | **Autopsy**、**DeepBlueCLI**、KAPE、FTK Imager、Volatility、PECmd、JumpList Explorer、Browser History Capturer/Viewer、ProcDump、Scalpel、Event Viewer |
| **5** | **SIEM（ログ監視・分析）** | SIEM の仕組み、ログ収集・正規化・相関分析、Windows Event Log / Sysmon、Sigma ルール、**Splunk 実践検索** | ★★★（**最重要・最難関**） | **Splunk（SPLクエリ全般）**、Windows Event ID / Sysmon、Sigma |
| **6** | **Incident Response** | NIST SP 800-61 / PICERL ライフサイクル、検知・封じ込め・根絶・復旧、パケット解析、YARA、ケース管理、事後教訓 | ★★★（高） | **Wireshark（PCAP解析）**、CMD / PowerShell、YARA、TheHive5、MITRE ATT&CK |
| **+** | **BTL1 Exam Preparation** | 試験の進め方・出題対象ツール群の整理・最終確認 | ★★★（必読） | 試験前に必ず熟読すること（本番で使うツールの軸が明確になる） |

### 試験で特に問われやすい「コア5大領域」の必須チェック項目

1. **Splunk（SPL）**：
   - 基本検索：`index=`、`sourcetype=`、`host=`、`source=`、時間範囲指定（All time への切り替え忘れに注意！）
   - 頻出パイプコマンド：`stats count by ...`、`table`、`dedup`、`sort`、`top`、`rare`、`eval`、`rex`、`where`、`transaction`、`earliest` / `latest`
   - 重要 Windows Event ID の即答力：
     - ログオン関連：`4624`（成功）、`4625`（失敗）、`4648`（明示的資格情報）、`4672`（特権割当）
     - プロセス・サービス・永続化：`4688`（プロセス作成）、`7045`（新規サービス作成）、`4698`（スケジュールタスク作成）、`4720`（ユーザー作成）
     - PowerShell：`4103` / `4104`（スクリプトブロックログ）
     - Sysmon：`1`（プロセス作成）、`3`（ネットワーク接続）、`7`（イメージロード）、`11`（ファイル作成）、`12/13`（レジストリ）、`22`（DNSクエリ）
2. **Autopsy / Windows フォレンジック**：
   - ケース作成〜データソース追加〜Ingest Modules の適切な選択
   - 確認すべき定番アーティファクト：Web履歴・ダウンロード履歴、削除ファイル・ゴミ箱、実行履歴（Prefetch / UserAssist / Amcache）、LNK / JumpList、レジストリ（Runキー等の永続化）、ユーザーディレクトリ（Desktop / Downloads / AppData / Temp）、メール・ドキュメント、ハッシュ値計算
3. **Wireshark（PCAP解析）**：
   - 表示フィルタ：`ip.addr ==`、`ip.src ==`、`tcp.port ==`、`http`、`http.request.method == "POST"`、`dns`、`tls.handshake.extensions_server_name`、`frame contains "..."`
   - 操作：`Follow TCP/HTTP Stream`、`Export Objects -> HTTP / SMB`、`Statistics -> Conversations / Protocol Hierarchy / Endpoints`
4. **DeepBlueCLI / Windows イベントログ解析**：
   - `.evtx` ファイルに対して `.\DeepBlue.ps1 <evtxパス>` を実行し、パスワード推測・コマンドライン難読化・怪しいサービス登録・不審なPowerShell等を素早く炙り出す。
5. **フィッシングメール分析 & TI（VirusTotal / CyberChef / MITRE ATT&CK）**：
   - メールヘッダの読み方（下から上へ時系列で `Received` を追う、`From` vs `Return-Path` vs `Reply-To` の偽装確認、SPF/DKIM/DMARC 結果、`X-Originating-IP`）
   - Base64 / Hex / URL エンコード / XOR 等のデコード（**CyberChef** の Magic や Recipe 活用）
   - ファイルの SHA-256 / MD5 ハッシュ取得 → ホスト側ブラウザの **VirusTotal** でマルウェアファミリー・挙動・通信先・関連IOCを調査（※機密ファイルそのものではなくまずハッシュ値で検索する習慣をつける）
   - 攻撃者の手口（TTP）を **MITRE ATT&CK** の正確な Technique ID（例：`T1566.001` 等）で素早く引く練習

---

## 6. ウェブ上の合格者・不合格者データから導く「どうすれば受かるか」

国内外の数十件の合格記・不合格体験記・Reddit AMA・公式FAQを横断分析した結果、**合否を分ける決定的な要因** は知識量そのものより **「実践反復」「検索できるノート」「調査メソッド」** の3点に集約されます。

### 6-1. 不合格者・苦戦者に共通する「5つの敗因」

| 敗因 | 実際の体験談から見えた実態 | 対策 |
| --- | --- | --- |
| **① Splunk（SPL）の準備不足** | 最も多い敗因。「IR実務経験者でも Splunk に不慣れで不合格になった」「Splunk が一番難しかった」という声が圧倒的多数。コース内ラボだけでは反復量が不足しがち。 | TryHackMe の Splunk 4ルーム＋BTLO（`Splunk IT`, `Drilldown`, `MIDDLEMAYHEM`）で自力でクエリを書けるレベルまで反復する。 |
| **② テキストを読むだけで満足** | 読み物（300+トピック）が充実しているため、受動的に読破しただけで受験してしまい、本番の24時間タイマー下で手が止まる。 | **ラボは最大3回リセット可能**。ウォークスルーを見ずにノーヒントで完走できるまで周回する。 |
| **③ 検索できないノート構成** | オープンブックなのに、教科書の丸写しノートになっており、必要なコマンドや Event ID を探すだけで何時間も消耗する。 | ドメイン別・ツール別に **「3秒で引けるチートシート＆調査プレイブック」** を自作する。 |
| **④ 単一ツールへの視野狭窄** | 日本人100点合格者の反省談：「普段ログ分析メインのため SIEM だけで答えを探して迷ったが、実はフォレンジック側に決定的な証拠があった」。 | **「SIEM・ディスク・ネットワーク・メール・TI」を必ず横断照合** する癖をつける。 |
| **⑤ 考えすぎ（Overthinking）＆ケアレスミス** | 終盤に不安になって正解を書き換え 65%（あと1問！）で落ちた例や、クリップボード100文字制限で回答文字列が切れていた例。 | 設問の誘導（ヒント）を素直に読む。回答は文字切れ・書式指定を徹底確認し、根拠なく変更しない。 |

---

### 6-2. 合格者・Gold Coin（90%+）獲得者の共通戦略

1. **「公式コース＋ラボ完全消化」を大前提にしつつ、コア5ツールを外部ラボで補強する**
   - 公式FAQにもある通り、試験に出る概念・ツール自体はコース内で網羅されています。ただし「初見で24時間以内に迷わず使いこなす習熟度」まで引き上げるには、**コースラボのリセット周回＋TryHackMe（Splunk/Wireshark）＋BTLO数題** の組み合わせが鉄板です。
2. **「5-Minute Writeups」で記憶を定着させる（100%合格者メソッド）**
   - 各セクションを終えたらスマホのタイマーを5分にセットし、学んだ内容・コマンド・手順を何も見ずに書き出す。翌日、前日のメモを見返してから次のセクションへ進むだけで理解度が劇的に上がります。
3. **「自作インシデント調査プレイブック」を事前に完成させる**
   - Obsidian / Notion / OneNote / Markdown 等（自分が `Ctrl+F` で爆速検索できるツール）に、以下のテンプレートを用意しておく：
     - **フィッシング調査手順チェックリスト**（ヘッダ確認項目 → URL調査 → 添付ハッシュ抽出 → VirusTotal / サンドボックス確認）
     - **Splunk SPL コピペ用スニペット集**（※100文字以内に収まる短めスニペットも用意！）
     - **Wireshark フィルタ＆オブジェクト抽出手順**
     - **Autopsy / DeepBlueCLI / Volatility コマンド早見表**
     - **Windows Event ID / Sysmon ID 早見表**
     - **MITRE ATT&CK 頻出テクニック早見表**
4. **「攻撃者側の思考」を少しだけ持っておく**
   - 日本人合格者からも「防御資格だが、攻撃（レッドチーム）がどう侵入し、どうやって永続化・横展開・情報窃取するかを知っていると調査が格段に速い」との声が多いです。CTF や攻撃シナリオの流れ（Kill Chain）を意識してログを見ると点と点が線になります。

---

## 7. 24時間実技試験のタイムマネジメント＆当日チェックリスト

BTL1 は「短距離走」ではなく **「24時間のミニマラソン」** です。多くの合格者は実質 **6〜15時間** で解き終えていますが、**あえて睡眠・休憩を挟んで翌朝にクリアな頭で見直す** ことが Gold Coin（90%以上）への最短ルートです。

### 7-1. 推奨 24時間モデルスケジュール（例：金曜 12:30 開始 or 土曜 09:00 開始）

| フェーズ | 経過時間の目安 | やること |
| --- | --- | --- |
| **Phase 1: 全体把握＆準備** | 0:00 〜 0:45 | **まだツールを触らない！** ブリーフィングと **全20問をすべて通読**。各問が求める「証拠の種類」と「回答フォーマット」を一覧化（お買い物リスト作成）。ローカルメモに ①ケース概要 ②IOC一覧 ③UTCタイムライン ④Q1〜Q20管理表 の4枠を作る。 |
| **Phase 2: 一次調査（初動〜得点確保）** | 0:45 〜 6:00 | 解きやすい問題（フィッシング解析・明白なログ・基本IOC等）から確実に仕留め、勢いをつける。見つかった IP / ドメイン / ハッシュ / ユーザー名 / 時刻（UTC）はすべてタイムラインとIOC表に即記録。 |
| **Phase 3: 深掘り調査** | 6:00 〜 11:00 | 重めの Splunk 相関分析・Autopsy フォレンジック・PCAP 解析に集中。**30〜45分詰まった問題は一旦保留（Park）して次の問題へ** 移る（別問題の調査中に答えが見つかることが非常に多い）。 |
| **Phase 4: しっかり休憩・睡眠** | 11:00 〜 19:00 | **絶対に徹夜しない！** 散歩・食事・7〜8時間の睡眠で脳をリセットする（SNSは見ず、頭を拡散モードにする）。 |
| **Phase 5: 保留問題の回収** | 19:00 〜 22:00 | フレッシュな頭でタイムライン全体を見直し、保留していた難問を別のツール・別の視点から解き直す。 |
| **Phase 6: 最終検品＆提出** | 22:00 〜 23:30 | 全20問の **フォーマット適合・文字切れ（100文字制限）・複数エビデンスでの裏付け** を最終チェックし、余裕を持って提出！（24時間超過＝自動不合格なのでギリギリまで粘りすぎない） |

> **📝 タイムライン記録の例（ローカルメモ・テキスト推奨）**
> ```text
> [Incident Timeline (UTC)]
> 202X-XX-XX 09:12:04 UTC | Phishing email received by userA from attacker@example.com (IP: x.x.x.x)
> 202X-XX-XX 09:15:30 UTC | Attachment (invoice.xxx, SHA256: ...) opened -> spawned powershell.exe
> 202X-XX-XX 09:16:12 UTC | Outbound C2 connection to y.y.y.y:443 observed in PCAP & Sysmon Event ID 3
> ```
> ※タイムゾーンのズレ（UTC vs ローカル時刻）に常に注意し、**必ず UTC 基準で統一** しましょう。

---

### 7-2. 受験前〜提出直前チェックリスト

#### 受験前日まで
- [ ] コース内ラボをすべて完了し、苦手なラボ（特に Splunk / Autopsy / Wireshark）をリセットして再演習した
- [ ] 最終セクション「**BTL1 Exam Preparation**」を隅々まで読んだ
- [ ] 検索しやすい自作チートシート＆プレイブックをローカルに整備した
- [ ] **24時間まるごと確保できる日程**（できれば翌日も休みの週末）を押さえた
- [ ] **試験有効期限（12ヶ月）の 11日以上前** である（万一の10日間クールダウン＋2回目受験のため。理想は教材が見返せる **4ヶ月以内**）
- [ ] 有線LAN・電源・飲み物・軽食を準備し、VPNや自動IP切替をオフにした
- [ ] 生成AIツール（ChatGPT / Claude / Copilot 等）のタブ・拡張機能・デスクトップアプリをすべて閉じた

#### 提出直前（最後の1時間）
- [ ] 全20問すべてに回答が入っている（未記入ゼロ）
- [ ] **クリップボード100文字制限で回答文字列の末尾や途中が切れていないか、全問1文字ずつ目視確認した**
- [ ] 各問の指定フォーマット（時刻書式、大文字/小文字、フルパスかファイル名か、IP:PortかIPのみか、MITRE IDの形式、defang有無など）に完全一致している
- [ ] 確信が低い問題について、SIEM・ディスク・PCAP・メールの複数ソースで裏付けを取り直した
- [ ] タイムライン全体として攻撃のストーリーに矛盾がない

#### 提出後
- [ ] 自動採点結果と不正解フィードバックを保存・確認する（70%以上で合格、初回90%以上で Gold Coin）
- [ ] 「自分の回答は正しかったはず（表記揺れ等）」と感じる問題があれば、**5営業日以内** に `Training Exam` タブから **Manual Review** を申請する（点数は下がらない）
- [ ] Manual Review を申請した場合は、**審査完了（目安10営業日）を待ってから物理リワードを請求する**

---

## 8. 購入前〜受験完了までのモデルスケジュール

基本情報技術者試験（FE）合格後から BTL1 取得までを無理なく駆け抜けるモデル計画です。

```text
[Phase 0] 基本情報技術者試験（FE）受験・合格
   └─ ネットワーク・セキュリティ・OS の基礎用語と理論を固める
        │
        ▼
[Phase 1] 無料・格安リソースで事前ギャップ埋め（2〜4週間）
   ├─ Centri 無料コース：BTL1 Demo ＋ BTJA（無料6コース）＋ Intro to PowerShell
   ├─ TryHackMe：Splunk 4ルーム ＋ Wireshark ルーム
   └─ Autopsy 8-Hour Online Training（無料）＆ BTLO 無料 Challenges
        │
        ▼
[Phase 2] 学生認証＆ベストタイミングで購入
   ├─ サポートチケット（件名：Validate Student Status）で学割 10% OFF 認証を先に通す
   ├─ 10〜11月なら Black Friday（10% OFF ＋ BTLO 1ヶ月無料）を狙う
   │   （※BTLO 1ヶ月無料は購入日から即開始なので、すぐ予習に使い切る！）
   └─ それ以外の時期なら学割 £359.10 で購入し、まとまった時間が取れる日に「Start」を押す
        │
        ▼
[Phase 3] BTL1 コース＆ラボ集中学習（6〜10週間／4ヶ月期限内に余裕を持って完走）
   ├─ Week 1    : Domain 1（Security Fundamentals / 特にAD）＋ Domain 2（Phishing）
   ├─ Week 2    : Domain 3（Threat Intelligence / MITRE ATT&CK）
   ├─ Week 3〜4 : Domain 4（Digital Forensics：Autopsy / DeepBlueCLI / Volatility / Windows解析）
   ├─ Week 5〜6 : Domain 5（SIEM / Splunk を徹底反復＋TryHackMe/BTLO補強）
   ├─ Week 7    : Domain 6（Incident Response / Wireshark）＋ Exam Preparation
   └─ Week 8〜10: 苦手ラボのリセット周回 ＋ BTLO 実践ラボ ＋ 自作チートシート最終化
        │
        ▼
[Phase 4] 24時間実技試験に挑戦（開始から4ヶ月以内の週末に受験！）
   └─ タイムライン駆動で丁寧に調査・睡眠を挟んで見直し → 合格＆Gold Coin（90%+）獲得！
```

---

## 9. 参考ソース一覧

本ガイドは、以下の公式情報および国内外の受験者レビュー・検証記事（2026年12月時点）をもとに作成しています。

### Centri（旧 Security Blue Team）公式情報
- [Blue Team Level 1 (BTL1) 公式ページ（価格・シラバス・FAQ）](https://www.centri.org/certifications/blue-team-level-1)
- [Centri Support: Discounts（学割10%・手動認証・セール併用不可規約）](https://support.centri.org/hc/en-gb/articles/11802106331164-Discounts)
- [Centri Support: Certification and Exam Access（4ヶ月/100h/12ヶ月/Pre-Access/延長/リテイク規約）](https://support.centri.org/hc/en-gb/articles/11520624967836-Certification-and-Exam-Access)
- [Centri Support: BTL1 Exam Format（24時間・20問・70%/90%・10日クールダウン）](https://support.centri.org/hc/en-gb/articles/11316638140444-BTL1-Exam-Format)
- [Centri Support: Exam Integrity Policy（生成AI禁止・スクショ禁止・NDA・違反処分）](https://support.centri.org/hc/en-gb/articles/27767888402972-Exam-Integrity-Policy)
- [Centri Support: Exam Result Review Policy & Marking Timeframes（5営業日以内申請・10営業日審査）](https://support.centri.org/hc/en-gb/articles/11317034290844-Exam-Result-Review-Policy-Marking-Timeframes)
- [Centri Support: Lab Access and Troubleshooting Guide（100文字クリップボード制限・VMネット制限・起動時間）](https://support.centri.org/hc/en-gb/articles/11480096441500-Lab-Access-and-Troubleshooting-Guide)
- [Centri Support: Navigating the eLearning Platform（日本語含む9言語対応とラボ/試験の英語限定仕様）](https://support.centri.org/hc/en-gb/articles/19096104682012-Navigating-the-eLearning-Platform)
- [Centri Support: Payments, Billing & Refunds（Stripe決済・Start前の全額返金規定）](https://support.centri.org/hc/en-gb/articles/11316947577372-Payments-Billing-Refunds)
- [Centri Support: Certification Content Access Extension（31日/62日延長規定）](https://support.centri.org/hc/en-gb/articles/11308638792348-Certification-Content-Access-Extension)
- [Centri Support: Certification Validity, Renewal & CPE Policy（生涯有効・CPE扱い）](https://support.centri.org/hc/en-gb/articles/24266345509660-Certification-Validity-Renewal-CPE-Policy)
- [Centri Support: Physical Reward Customs, Duties & Shipping Information（海外配送・関税・申告額）](https://support.centri.org/hc/en-gb/articles/13476102892060-Physical-Reward-Customs-Duties-Shipping-Information)
- [Centri Support: Security Blue Team is now Centri（2026年6月1日リブランド公式案内）](https://support.centri.org/hc/en-gb/articles/27011790069276-Security-Blue-Team-is-now-Centri)
- [Centri Support: Free Courses & Completion Certificates（無料デモ・BTJA等14コース一覧）](https://support.centri.org/hc/en-gb/articles/11316274536476-Free-Courses-Completion-Certificates)
- [Centri Black Friday 2026 Terms and Conditions（2026年セール期間・BTL1 10% OFF＋BTLO 1ヶ月無料・併用不可規約）](https://centri.org/black-friday-terms-conditions)
- [Centri 公式ブログ: Is BTL1 Good for Beginners in 2026?](https://www.centri.org/blog/posts/is-btl1-good-for-beginners-2026)

### 日本語・海外の合格体験記・攻略レビュー・データ
- [【資格試験】Blue Team Level 1 に合格しました（100点合格・文字数制限の罠・OSDA比較） - セキュリティ猫の備忘録](https://nekochansecurity555.hatenablog.com/entry/2024/02/03/083916)
- [Blue Team Level 1 gold coinを獲得しました（日本からのping値・Autopsy/LetsDefend/CyberDefenders活用） - 4ensiX](https://zarat.hatenablog.com/entry/2022/06/20/223559)
- [Blue Team Level 1を取ったので少し経験をシェア（タイムライン整理・BTLO活用・到着期間） - Qiita](https://qiita.com/leolui2004/items/566efeef3667b53950cb)
- [Blue Team Level 1 (BTL1) Exam Review & Tips（95% Gold Coin・ラボ3回リセット・BTLO推奨ラボ・タイムライン例） - Tech With Z (2025/2026)](https://techwithz.com/posts/btl1-review)
- [How to Pass the BTL1 Exam in 2026: A Study Plan for the 24-Hour Practical（6週間計画・24時間配分・敗因分析） - CertCrush (2026)](https://certcrush.app/blog/how-to-pass-btl1-2026-study-plan-24-hour-practical)
- [BTL1 - Blue Team Level 1, Course Review（100%合格・5-Minute Writeups・金曜12:30開始戦略） - FDCA.dk](https://fdca.dk/blog/btl1-blue-team-level-1-course-review)
- [BTL1 Review (EN ver.)（非.edu学生認証・Black Friday 2024実績・BTLO推奨ラボ） - Mirthz_Blog](https://mirthz.xyz/blog/btl1-enreview)
- [Reddit r/SecurityBlueTeam 合格者・再受験者スレッド集（Splunk対策・TryHackMe/BTLO演習リスト・Overthinking教訓）](https://reddit.com/r/SecurityBlueTeam/comments/1f93f9x/passed_btl1_heres_what_i_did_to_prepare)
- [GBP/JPY 為替レート履歴（2026年12月実績） - Investing.com / ExchangeRates.org.uk](https://investing.com/currencies/gbp-jpy-historical-data)
