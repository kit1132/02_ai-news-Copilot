# デイリーチェック対象サイト

## 取得方法の凡例

- **WebFetch**: HTMLページを直接取得する
- **RSS**: RSS/Atom フィードを取得し、XMLから新着エントリを抽出する
- **WebSearch**: 検索エンジン経由で情報を取得する
- **Microsoft Learn MCP**: Microsoft Learn MCP サーバー経由でドキュメントを取得する（`learn.microsoft.com` 配下で WebFetch が403の場合も安定して取得できる）

各ソースの「取得方法」は優先順序を示す。フォールバック条件（403/429時の挙動、リトライ手順など）の詳細は `fetch-flow.md` を参照。

RSS URLの記載がないソースはRSS未提供。Cloudflare等のbot対策によりWebFetchが常時403を返すソースは、WebSearchが実質的なプライマリ手段となる。

`learn.microsoft.com` 配下のソースはCloudflare未使用のためWebFetchが安定する傾向がある。

## 優先度の分類基準

- **最優先**: M365 Copilot / Copilot Studio / Power Platform の公式一次情報源。毎日確認必須
- **高優先**: 個別製品ブログ・計画系ドキュメント・コミュニティ情報・トレンド。毎日〜週2回確認
- **週次確認**: 速報性より実装パターンの収集が目的のソース。週1回確認

---

## 最優先

### Copilot Studio - What's New
- URL: https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new
- 取得方法: Microsoft Learn MCP → WebFetch → WebSearch
- 注目点: 新機能リリース（Preview/GA）、モデル変更（GPT-4o→GPT-5等）、破壊的変更、VS Code拡張、エージェント評価機能
- 頻度: 毎日確認
- 備考: 2026-06-07・06-08 に Learn MCP 経由で安定取得を確認（B-001採用、2026-06-10）。WebFetch は403になる日がある

### Microsoft 365 Copilot Release Notes
- URL: https://learn.microsoft.com/en-us/copilot/improve/release-notes （旧 `copilot/microsoft-365/release-notes` → `microsoft-365/copilot/release-notes` → `copilot/release-notes` → `copilot/improve/release-notes` と 301 が3段で続く。Learn MCP 経由では 301 が見えず転送先の本文が返る）（B-049採用、2026-10-19。B-087採用、2026-12-21）
- 取得方法: Microsoft Learn MCP → WebFetch
- 注目点: M365 Copilot全体のリリースノート（Word/Excel/PowerPoint/Outlook/Teams各アプリ別）。Agent Mode、ライセンス変更、新エージェント追加
- 頻度: 毎日確認
- 備考: ページが18,000行超と巨大なため、Microsoft Learn MCP で取得し grep で差分確認する（B-002採用）。隔週更新の傾向あり（例: 6/2 の次は 6/16 前後見込み。B-003採用、2026-06-10）。**Learn MCP が使えない場合も WebSearch の二次メディア要約で代替せず、WebFetch で本ページを直接取得し分割読みすること（一次確認基準は `fetch-flow.md` 参照。B-009採用、2026-07-02）**
  ⚠️ **最新バッチの有無を `microsoft_docs_search` の返す日付見出しの並びで判定しない。`microsoft_docs_fetch` でページ本文を取得し、先頭の `## ` 見出し（＝最新バッチ日）を直接読んで判定すること。** docs_search は「新着の存在に気づく」用途に限定する。2026-07-30・07-31 は docs_search が July 15 → July 01 → June 16 の順で返したため「7月の追加バッチはゼロ」と誤判定したが、08-01 に docs_fetch で本文先頭を読むと「July 29, 2026」（対象期間 7/15〜7/29・全10項目）だった。取りこぼした10項目には Agent Builder の SharePoint リスト知識ソース対応（Roadmap 561920）が含まれる（B-019採用、2026-08-02）
  項目数は All features タブ（HTML では `tabpanel_1_all`）にある最新バッチの `## ` 節だけで数え、節内の `What changed:` 行の数を項目数とする。端末別のタブ（Windows / Web / Android / iOS / Mac）は同じ項目の再掲なので足さない。同じ日付の `## ` 見出しが2回以上現れたら、最初の節だけを数える（B-088採用、2026-12-21。実例: December 15 バッチは All features タブで34項目。HTML で次に並ぶ Windows タブの4を足すと38になる）

### Microsoft 365 Roadmap
- URL: https://www.microsoft.com/en-us/microsoft-365/roadmap
- RSS URL（優先）: https://www.microsoft.com/releasecommunications/api/v2/m365/rss
- API URL: https://www.microsoft.com/releasecommunications/api/v1/m365 （機能 ID 単位の JSON。status・GA 予定月・製品タグを読む）
- 検索キーワード（WebSearch用）: `Microsoft 365 roadmap Copilot Studio agent 2026`
- 取得方法: RSS → API → WebSearch
- 注目点: リリース予定機能、GA時期、プレビュー開始。Release Notesが「過去の変更」なのに対し、こちらは「未来の予定」を追う情報源。**GA の判定は Roadmap 項目の status の変化（`In development` → `Rolling out` → `Launched`、または `Cancelled`）と製品ブログの GA 宣言で行う。What's New の Preview 表記や Release Wave の緑チェックは根拠にしない**
- 新規判定: RSS の `pubDate` をバッチ（同じ時刻帯の一括起票）単位で見て、前回確認以降のバッチを新規とする。総項目数の増減では判定しない（新規バッチの件数と総項目数の増分が一致しない実例がある）
- 頻度: 毎日確認
- 備考: Power Platform / Dynamics 365 のリリース計画（Release Wave）は 2026年10月に Microsoft Learn でアーカイブされ、計画情報はこの Roadmap（AI at Work roadmap。`aka.ms/AIatWorkRoadmap` も同じページへ転送）に統合された。Release Planner は 2026-11-15 までに退役する。旧 `release-plan/` 配下の 301・404 は障害として記録しない。Roadmap の Web ページは SPA で WebFetch では中身が取れないため、RSS・API を使う（B-046・B-047 採用、2026-10-19）

### Microsoft Copilot Blog
- URL: https://www.microsoft.com/en-us/copilot/blog/copilot-studio/
- RSS URL（優先）: https://www.microsoft.com/en-us/copilot/blog/copilot-studio/feed/ （取得時は末尾に `?x=<当日MMDD>` を付ける）
- 検索キーワード（WebSearch用）: `Microsoft Copilot Studio blog update 2026`
- 取得方法: RSS → WebFetch → WebSearch
- 注目点: Copilot Studioの月次「What's New」ブログ、マルチエージェント、MCP対応、新モデル追加、ガバナンス機能
- 頻度: 毎日確認
- 備考: Copilot Studio カテゴリの記事を対象とする。learn.microsoft.com の What's New とは別軸で、背景説明・戦略的文脈が含まれる。RSS URL は2026-06-10に疎通確認済み（microsoft.com は UA により 403 のことがあるため、失敗時は WebSearch へ）。旧 URL（`microsoft-copilot/blog/copilot-studio/` 配下）は 301 で上記へ転送される（RSS で 2026-09-17 に確認）（B-070採用、2026-10-19）。クエリ無しの RSS は CDN のキャッシュ版を返し、当日の新着を落とすことがある（B-077採用、2026-10-19）

### Power Platform Blog
- URL: https://www.microsoft.com/en-us/power-platform/blog/
- RSS URL（優先）: https://www.microsoft.com/en-us/power-platform/blog/feed/ （取得時は末尾に `?x=<当日MMDD>` を付ける）（B-077採用、2026-10-19）
- 代替URL（子カテゴリ）:
  - Power Apps: https://www.microsoft.com/en-us/power-platform/blog/power-apps/
  - Power Automate: https://www.microsoft.com/en-us/power-platform/blog/power-automate/
- 検索キーワード（WebSearch用）: `Power Platform blog update 2026`
- 取得方法: RSS → WebFetch → WebSearch
- 注目点: 月次「What's New in Power Platform」Feature Update記事が最重要。Power Apps/Power Automate/Copilot Studio横断の更新情報、ガバナンス・ライセンス変更、コミュニティ情報
- 頻度: 毎日確認
- 備考: 親ページで全体を確認後、子カテゴリの個別記事も高優先セクションで別途監視する。**HTML 一覧ページは WebFetch が 200 でも記事が欠けることがある**（2026-07〜09 に月次記事を含む新着を最長11日取りこぼした）。新着の判定は親 RSS で行い、HTML 一覧を使うときは最新記事の日付ではなく、既知の公開済み記事が一覧に含まれているかで判断する（B-010採用、2026-10-19）

### M365 Message Center Archive
- URL: https://mc.merill.net/
- RSS URL（優先）: https://mc.merill.net/rss.xml
- 検索キーワード（WebSearch用）: `Microsoft 365 Message Center Copilot Power Platform 2026`
- 取得方法: RSS（`curl --compressed`）→ WebFetch → WebSearch
- 注目点: テナント管理者向け変更通知のアーカイブ。Roadmapが「予定」、Release Notesが「リリース済」に対し、こちらは「展開中の変更と影響範囲」を扱う
- 頻度: 毎日確認
- 備考: 非公式の個人運営アーカイブ（Merill Fernando氏）。公式Message Center（admin.microsoft.com）とは差分が生じる可能性あり。テナント管理者権限不要で閲覧できる点が利点
  新着は、前回記録した先頭 MC の `pubDate` より新しい `pubDate` を持つ項目を全件拾う（更新された通知は、更新時刻の位置へ並び直す）。巡回のたびに、観測した先頭の MC 番号と `pubDate` を状態ファイルに残す（「新着なし」の日も残す）。先頭の `pubDate` が巡回時刻より半日以上古い日が多いが、アーカイブ側の更新間隔とみられ、取り直しても新しくならない。前回の先頭からの全件読みで翌日に拾う。末尾に `?x=<当日MMDD>` を付けても害はないが、キャッシュ回避の効果は確かめられていない（B-086採用、2026-12-21。実例: 12/4 はトップページも、12/21 は別のクエリ値と HTML の一覧も、同じ先頭 MC だった）

### Copilot Studio Blog（Tech Community・公式）
- URL: https://techcommunity.microsoft.com/category/microsoft365copilot/blog/copilot-studio-blog
- RSS URL（取得はこちら必須）: https://techcommunity.microsoft.com/t5/s/gxcuf89792/rss/board?board.id=copilot-studio-blog
- 検索キーワード（WebSearch用）: `site:techcommunity.microsoft.com Copilot Studio blog 2026`
- 取得方法: RSS → WebSearch
- 注目点: Copilot Studio 製品チーム発の更新・技術・運用記事。マルチエージェント、Computer-using agents、ガバナンス白書（Administering and Governing Agents）等
- 頻度: 毎日確認
- 備考: 2026年春開設の専用公式ブログ（2026-06-10 追加）。**HTMLページは SSO リダイレクト/JSレンダリングのため取得不可。必ず RSS URL 経由で取得すること**

### Copilot Studio ライセンス・課金
- URL:
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/billing-licensing
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/billing-credit-overview
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/billing-credit-understand-display
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/billing-manage-buy-credits
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/enforcement-policy-credits
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management （標準ハーネスの消費レート表）
  - https://learn.microsoft.com/en-us/power-platform/admin/manage-copilot-studio-copilot-credits-capacity （PPAC の容量管理）
  - https://learn.microsoft.com/en-us/power-platform/admin/manage-usage-microsoft-copilot-harness （Microsoft Copilot ハーネス（旧 GitHub Copilot ハーネス、2026-10-28 改名）の課金統制）
- 取得方法: Microsoft Learn MCP → WebFetch
- 注目点: ハーネス別の課金方式と課金開始点、Copilot Credits の消費レート、容量割当とオーバレージ、枯渇時のエンフォースメント、購入経路、従量課金の発効日
- 頻度: 毎日確認（`updated_at` / `git_commit_id` の突合。値が動いた日だけ本文を読む）
- 備考: 課金3本（`billing-credit-overview` / `billing-manage-buy-credits` / `enforcement-policy-credits`）は `agents-experience/` 配下へ移り、ルート直下の旧パスは 301 ではなく 404 を返す。**Learn にあるのはクレジットの消費レートまでで、1クレジットあたりの USD 単価は月次 PDF（`aka.ms/CopilotCredits/LicensingGuide`・取得不可）にしか無い。取れない間はダイジェストに単価を載せない。** 状態ファイルでは「Copilot Studio ハーネス・課金」「Copilot Studio 課金レート表」「Copilot Credits の容量管理（PPAC）」の3節に記録する（B-022採用、2026-10-19）。`manage-usage-github-copilot-harness` など旧名を含む URL は改名で 301 / 404 になりうる。その場合は `fetch-flow.md` の恒久リダイレクト・404 の手順で差し替える（B-081採用、2026-12-21）
  上のページの本文の控えを `state/learn-pages/` に1ページ1ファイルで置く。ファイル名は `learn.microsoft.com/en-us/` より後ろのパスの `/` を `_` に置き換え、末尾を `.md` にしたもの（例: `microsoft-copilot-studio_agents-experience_billing-credit-overview.md`）。控えの中身は `curl -sS --compressed -H "Accept: text/markdown" <URL>` の出力をそのまま使う（Learn は本文を Markdown で返し、同じ版なら毎回同じ内容になる。先頭に `updated_at` も付く）。`git_commit_id` が動いた日は取り直し、`git show HEAD:<控えのパス>`（前回コミットした版）と `diff` で比べ、差分を状態ファイルに書いてから上書きする。`ms.date` が動かない改訂も、この diff で実質的な変更か再ビルドかを判定する。控えが無いページは、`git_commit_id` が動いていない日でも保存しておく。`curl` で 200 と `text/markdown` が返らなかった日は控えを上書きしない（WebFetch や MCP の要約で置き換えると、次の diff が全行になる）。URL を差し替えたときは、控えのファイル名も改める。比べる相手を HEAD の控えにするのは、セッション開始時の `git fetch origin main --depth=1` で履歴が1コミットに切られ、それより前の版をたどれないため（B-085採用、2026-12-21。実例: 12/6 の `billing-credit-overview` の改訂で、容量パックの節が今回消えたのかを前回の本文が無く特定できなかった）

### Copilot Studio ガイダンスハブ What's New
- URL: https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/whats-new
- 取得方法: Microsoft Learn MCP → WebFetch
- 注目点: 運用ガイダンスの新規記事・改訂、参照アーキテクチャ・事例の追加、Copilot Agent Kit の機能追加
- 頻度: 毎日確認（`updated_at` / `git_commit_id` の突合）
- 備考: モデルのライフサイクル管理・ハーネス比較・クレジット統制など、他の登録ソースに出ない記事がここにだけ載る。新規記事の判定は索引の `updated_at` ではなく、`guidance/toc.json` のリンク集合の前日差分で行う（B-034採用、2026-10-19）

### Copilot Cowork（What's New・モデル・管理者統制）
- URL（What's New）: https://learn.microsoft.com/en-us/copilot/cowork/whats-new
- URL（モデル）: https://learn.microsoft.com/en-us/copilot/cowork/cowork-models
- URL（管理者統制）: https://learn.microsoft.com/en-us/copilot/cowork/cowork-admin-governance
- URL（前提条件）:
  - https://learn.microsoft.com/en-us/copilot/cowork/cowork-local-browser
  - https://learn.microsoft.com/en-us/copilot/cowork/cowork-network-endpoints
  - https://learn.microsoft.com/en-us/copilot/cowork/cowork-plugin-development
- 取得方法: Microsoft Learn MCP → WebFetch
- 注目点: 月次の新機能節、モデルピッカーと effort レベル、管理者統制と使用量ベース課金
- 頻度: 毎日確認（What's New）／週1回確認（`cowork-models`・`cowork-admin-governance`・前提条件の3ページの精読）
- 備考: **モデルの追加・退役は What's New に載らず `cowork-models` にしか現れない。** 状態ファイルでは「Copilot Cowork What's New」「Copilot Cowork（モデル・ブラウザー統制）」の2節に記録する（B-048採用、2026-10-19）。前提条件の3ページは `ms.date` が動いた日に本文の数値（必要な Edge の最低版、エンドポイントのホストパターン・タイムアウト・App ID、プラグインの付随ファイルの数とサイズの上限、SKILL.md のトークン上限）を読み直し、状態ファイルに残した前回の値と突き合わせる（B-072採用、2026-10-20。実例: 9/19 に必要な Edge が 150 系から 152 系に上がったのを21日間見逃した）。登録 URL は `copilot/cowork/` 配下（旧 `microsoft-365/copilot/cowork/` は 301。新設ページは旧パスからの転送を持たない）（B-080採用、2026-12-21）
  上の6ページも、本文の控え（`state/learn-pages/`）と差分の取り方は「Copilot Studio ライセンス・課金」の備考と同じにする（B-085採用、2026-12-21。実例: `cowork-models` は 12/7〜12/10 に `ms.date` 11/6 のまま3回改訂されたが、どれも差分を特定できなかった）

---

## 高優先

### Power Automate Blog
- URL: https://www.microsoft.com/en-us/power-platform/blog/power-automate/
- 検索キーワード（WebSearch用）: `Power Automate blog update new feature 2026`
- 取得方法: WebFetch → WebSearch
- 注目点: Power Automate固有の新機能（クラウドフロー、デスクトップフロー、Process Mining、Computer Use Agent）。月次更新記事あり
- 頻度: 毎日確認
- 備考: Power Platform Blogの子カテゴリ。業務研修（Power Automate）に直結する情報源

### Power Apps Blog
- URL: https://www.microsoft.com/en-us/power-platform/blog/power-apps/
- 検索キーワード（WebSearch用）: `Power Apps blog update new feature 2026`
- 取得方法: WebFetch → WebSearch
- 注目点: Power Apps固有の新機能（モダンコントロール、コードアプリGA、vibe.powerapps.com（AIコードアプリビルダー、Public Preview）、MCP Server連携）。月次更新記事あり
- 頻度: 毎日確認
- 備考: Power Platform Blogの子カテゴリ。業務研修（Power Apps）に直結する情報源

### Microsoft 365 Developer Blog
- URL: https://devblogs.microsoft.com/microsoft365dev/
- RSS URL（優先）: https://devblogs.microsoft.com/microsoft365dev/feed/
- RSS URL（Copilot 絞り込み）: https://devblogs.microsoft.com/microsoft365dev/category/microsoft-365-copilot/feed/
- 検索キーワード（WebSearch用）: `Microsoft 365 Developer Blog Copilot agents 2026`
- 取得方法: RSS → WebFetch → WebSearch
- 注目点: declarative agents、Agents SDK、Copilot API、Teams AI、Graph 等の拡張開発一次情報
- 頻度: 毎日確認
- 備考: 2026-06-10 追加。WordPress 系で WebFetch との相性良好

### Tech Community - Microsoft 365 Copilot Blog
- URL: https://techcommunity.microsoft.com/blog/microsoft365copilotblog
- RSS URL（取得はこちら必須）: https://techcommunity.microsoft.com/t5/s/gxcuf89792/rss/board?board.id=microsoft-copilot-blog （旧 `board.id=Microsoft365CopilotBlog` は 200・`<item>` 0件を返す）（B-063採用、2026-10-19）
- 検索キーワード（WebSearch用）: `site:techcommunity.microsoft.com "Microsoft 365 Copilot" 2026`
- 取得方法: RSS → WebSearch
- 注目点: 月次「What's New in Microsoft 365 Copilot」記事が最重要。公式Release Notesより詳細な背景説明・活用事例・管理者向けガイダンスが含まれる
- 頻度: 毎日確認
- 備考: HTMLページは SSO リダイレクトのため取得不可。board RSS は WebFetch で取得可能と確認済み（2026-06-10。旧備考「robots.txt でブロック」は board RSS には当てはまらない）

### Microsoft 365 Blog（本体）
- URL: https://www.microsoft.com/en-us/copilot/blog/
- RSS URL（優先）: https://www.microsoft.com/en-us/copilot/blog/feed/ （取得時は末尾に `?x=<当日MMDD>` を付ける）
- 検索キーワード（WebSearch用）: `Microsoft 365 blog announcement Copilot 2026`
- 取得方法: RSS → **WebSearch 照合（毎日併用）** → WebSearch
- 注目点: M365 全体の大型発表・ライセンス/料金変更の初出（Microsoft Scout、Work IQ、M365 Copilot 新デザイン等）
- 頻度: 毎日確認
- 備考: 2026-06-10 追加。microsoft.com は UA により 403 を返すことがある。失敗時は WebSearch へ。日次の細かい更新は Release Notes / Roadmap と重複するため大型発表のみ拾う。
  ⚠️ **RSS の WebFetch が 200 でも先頭エントリが最新とは限らない。** `site:microsoft.com/en-us/microsoft-365/blog 2026` 等での WebSearch 照合を毎日併用し、`.last-check-state.md` の最新記事日付と突合すること。2026-08-01 は同一 RSS URL を WebFetch して「6/25 の Copilot in Excel 記事が最新」と判定したが、08-02 の取得では 7/30 の "The next measure of AI momentum is work transformed"（有償3,000万シート・展開ベンチマーク等の一次数値を含む）が先頭にあり、過去の全 digest に未掲載だった。**Release Notes の B-019 と同じ「単一の取得経路が最新項目を落とす」類型**（B-020採用、2026-08-02）
  ⚠️ **旧 URL（`microsoft-365/blog/` 配下）は 301 で `copilot/blog/` 配下へ転送される（RSS で 2026-09-17 に確認）。転送先は Copilot ブログ全体のフィードで、M365 ブログ専用ではない。** Microsoft Copilot Blog（Copilot Studio カテゴリ）と守備範囲が重なる（B-070採用、2026-10-19）。クエリ無しの RSS は CDN のキャッシュ版を返し、当日の新着を落とすことがある（B-077採用、2026-10-19）

### Microsoft Partner Center 月次アナウンス
- URL（索引）: https://learn.microsoft.com/en-us/partner-center/announcements/
- URL（当月）: `https://learn.microsoft.com/en-us/partner-center/announcements/<YYYY>-<month>`（例: https://learn.microsoft.com/en-us/partner-center/announcements/2026-october ）
- 取得方法: Microsoft Learn MCP → WebFetch
- 注目点: M365 Copilot / Agent 365 のライセンス前提条件、CSP での提供開始、スペシャライゼーション要件、価格改定、プロモーションの期限
- 頻度: 毎日確認（`updated_at` の突合。月内にも項目の追記が続くため）
- 備考: 登録ソースのどれにも出ない、期限つきのライセンス一次が載る。URL は `<年>-<月>` 形式で、旧 `<月>-<年>` 形式は 404 を返す。当月ページは索引から当月のリンクを取って開く（月初の数日は 404 のことがある）。状態ファイルでは「M365 Licensing / Packaging」節に記録する（B-013採用、B-067 を統合、2026-10-19）
  改訂で節が消えたときは、撤回とも存続とも書かず「ページから消えた（撤回の告知なし）」と記録し、ダイジェストの「次の節目」から期日を外さない。撤回と扱うのは、Message Center・製品ブログ・同ページの本文が撤回を告げたときだけにする。このページも本文の控えを「Copilot Studio ライセンス・課金」の備考（B-085）と同じ手順で `state/learn-pages/` に残し、`updated_at` が動いた日は控えとの差分で `## ` 見出しの増減を確かめる。消えた節は、元の発効日を過ぎるまで、`updated_at` が動くたびに戻ったかを確かめる（B-083採用、2026-12-21。実例: 「Update on the Microsoft Data Governance strategy」の節は 11/11 に消え、11/12 に Date を改めて戻った）

### Agent 365 Blog（Tech Community・公式）
- RSS URL（取得はこちら必須）: https://techcommunity.microsoft.com/t5/s/gxcuf89792/rss/board?board.id=agent-365-blog
- 検索キーワード（WebSearch用）: `site:techcommunity.microsoft.com "Agent 365" 2026`
- 取得方法: RSS → WebSearch
- 注目点: 月次「What's new in Agent 365」記事、Agent Registry と Registry sync、マルチテナント管理、Copilot Credits のコスト管理
- 頻度: 毎日確認
- 備考: `ai-tools.md` が対象とする Microsoft Agent 365 の製品ブログ。HTML ページは取得できないため RSS を使う。旧 `board.id=Agent365Blog` は 200・`<item>` 0件を返す（B-032採用、2026-10-19）

### SharePoint Blog（Tech Community・公式）
- RSS URL（取得はこちら必須）: https://techcommunity.microsoft.com/t5/s/gxcuf89792/rss/board?board.id=SPBlog
- 検索キーワード（WebSearch用）: `site:techcommunity.microsoft.com "Copilot in SharePoint" 2026`
- 取得方法: RSS（`curl --compressed`）→ WebSearch
- 注目点: 月次「What's New in Copilot in SharePoint」記事、Copilot in SharePoint の提供形態・管理者制御・Copilot Credits を使う機能
- 頻度: 毎日確認
- 備考: `ai-tools.md` が対象とする「SharePoint の AI 機能」の一次。記事の HTML は 403 のことがあるが、RSS が本文を含む。`board.id=SPBlog` は旧 ID のまま有効。`<item>` が0件なら改称を疑う（`fetch-flow.md`「200 を返すが中身が空のフィードの扱い」）。状態ファイルでは「SharePoint Blog / Copilot in SharePoint」節に記録する（B-015採用、2026-10-20。未登録の間に 10/15 の記事を取りこぼした）

### Copilot Managed Runtime Blog（Tech Community・公式）
- RSS URL（取得はこちら必須）: https://techcommunity.microsoft.com/t5/s/gxcuf89792/rss/board?board.id=copilot-managed-runtime-blog
- 検索キーワード（WebSearch用）: `site:techcommunity.microsoft.com "Copilot Managed Runtime" 2026`
- 取得方法: RSS（`curl --compressed`）→ WebSearch
- 注目点: CMR の GA・ALM・統制・課金（Power Apps Premium の自動割り当て等）
- 頻度: 毎日確認
- 備考: Copilot Managed Runtime（CMR）の製品ブログ。RSS が本文を含む（2026-12-24 実測: `<item>` 2件、`description` は各7,000字前後）。`<item>` が0件なら改称を疑う（`fetch-flow.md`「200 を返すが中身が空のフィードの扱い」）。`pubDate` は付け替わることがある（11/18 号で既報の GA を告げる記事が、12/16 の `pubDate` で入っている）ので、新着は日付だけでなく記事 ID（URL 末尾の番号）でも判定する。状態ファイルでは「Copilot Managed Runtime Blog（Tech Community・公式）」節に記録する（B-089採用、2026-12-24。未登録の間、12/16 の ALM の告知を 12/22 号まで載せられなかった）

### Qiita タグフィード（日本語実務情報）
- RSS URL（すべて巡回）:
  - https://qiita.com/tags/copilotstudio/feed
  - https://qiita.com/tags/powerplatform/feed
  - https://qiita.com/tags/powerautomate/feed
  - https://qiita.com/tags/powerapps/feed
- 取得方法: RSS
- 注目点: 日本の実務者による検証記事・ハマりどころ・活用事例。研修コンテンツのネタ元
- 頻度: 毎日確認
- 備考: 2026-06-10 追加。フィードには直近4件程度しか含まれないため毎日巡回が前提。ダイジェストには有用な記事のみ厳選して掲載する（全件転載しない）

### Zenn トピックフィード（日本語開発者情報）
- RSS URL（すべて巡回）:
  - https://zenn.dev/topics/copilotstudio/feed
  - https://zenn.dev/topics/powerplatform/feed
  - https://zenn.dev/topics/powerautomate/feed
- 取得方法: RSS
- 注目点: Qiita よりやや開発者寄りの日本語記事
- 頻度: 毎日確認
- 備考: 2026-06-10 追加。ダイジェストには有用な記事のみ厳選して掲載する

### X (トレンド検索)
- 取得方法: WebSearch
- 検索キーワード例:
  - `"Microsoft Copilot update"`
  - `"Copilot Studio new feature"`
  - `"M365 Copilot release"`
  - `"Copilot Studio agent"`
  - `"Power Platform update"`
  - `"Power Automate new feature"`
  - `"Power Apps new feature"`
  - `"Microsoft Copilot 新機能"`
  - `"Copilot Studio 活用"`
  - `"Power Platform 活用"`
  - `"Power Automate 新機能"`
  - `"Power Apps 新機能"`
- 注目点: 新機能のバズ、導入企業の知見共有、不具合報告、日本語コミュニティの反応
- 頻度: 毎日確認

---

## 週次確認

### Microsoft 365 & Power Platform Community
- URL: https://pnp.github.io/
- 検索キーワード（WebSearch用）: `Microsoft 365 Power Platform community call 2026`
- 取得方法: WebSearch
- 注目点: コミュニティコール（デモ・実装例）、PnPサンプル、実務ユースケース
- 頻度: 週1回確認
- 備考: 速報性よりも実装パターンの収集が目的。コミュニティコールは隔週開催

### M365 Copilot 開発者向け What's New
- URL: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/whats-new
- 取得方法: WebFetch → WebSearch
- 注目点: declarative agent manifest 新版、Agent Builder 新機能、Agent Registration API、Copilot policy settings API 等が月次セクションで蓄積
- 頻度: 週1回確認（月次更新のため）
- 備考: 2026-06-10 追加。learn.microsoft.com のため WebFetch 安定（Microsoft Learn MCP でも取得可）

### Copilot Studio Kit（Power CAT）リリース
- URL: https://github.com/microsoft/Power-CAT-Copilot-Studio-Kit/releases
- RSS URL（優先）: https://github.com/microsoft/Power-CAT-Copilot-Studio-Kit/releases.atom
- 取得方法: RSS → WebFetch
- 注目点: Copilot Studio のテスト自動化・ガバナンス支援キットの月次リリース（名称は「Copilot Agent Kit」へ移行中）
- 頻度: 週1回確認（ほぼ月次リリースのため）
- 備考: 2026-06-10 追加

### Power Platform Weekly
- URL: https://www.ppweekly.com/
- RSS URL（優先）: https://www.ppweekly.com/feed
- 取得方法: RSS → WebFetch
- 注目点: コミュニティキュレーションの週刊リンク集。公式＋コミュニティ記事の見落とし拾い（セーフティネット枠）
- 頻度: 週1回確認（毎週月曜発行のため月曜〜火曜に確認）
- 備考: 2026-06-10 追加。リンク集のため、重要記事は元ソースを WebFetch / WebSearch で確認してから掲載する

### Power Platform 重要な変更（非推奨のお知らせ）
- URL: https://learn.microsoft.com/en-us/power-platform/important-changes-coming
- 取得方法: WebFetch → WebSearch。毎日 `curl` で `<meta name="updated_at">` と `git_commit_id` を読み、前日と同じなら本文の再取得を省く。値が動いた日だけ本文を取得して `## ` 見出しの数を突き合わせ、増えた節を先頭から読む（B-058採用、2026-10-19）
- 注目点: Power Apps / Power Automate / Dataverse / コネクタの非推奨・廃止予定の公式一覧。破壊的変更の検知
- 頻度: 毎日確認（`updated_at` の突合のみ）（B-058採用、2026-10-19）
- 備考: 2026-06-10 追加。変更があった項目はダイジェストで「破壊的変更」として目立たせる。研修資料の陳腐化チェックにも使う。**節は発効日を本文に書くだけで、追記から発効まで1週間を切ることがある**（2026-09-04 追記の項目は発効まで5日）（B-058採用、2026-10-19）
  改訂で節が消えたときは、撤回とも存続とも書かず「一覧から消えた（撤回の告知なし）」と記録し、ダイジェストの「次の節目」から期日を外さない。撤回と扱うのは、Message Center・製品ブログ・同ページの本文が撤回を告げたときだけにする。このページも本文の控えを「Copilot Studio ライセンス・課金」の備考（B-085）と同じ手順で `state/learn-pages/` に残し、`updated_at` が動いた日は控えとの差分で `## ` 見出しの増減を確かめる。消えた節は、元の発効日を過ぎるまで、`updated_at` が動くたびに戻ったかを確かめる（B-083採用、2026-12-21。実例: 「Retirement of Describe it to design it in Power Automate」の節は 10/30 に消え、11/2 に同じ本文で戻った。11/30 の退役は MC1537406 が告げた）

### M365 Copilot プロンプト作成コース（MS-4005 動画コレクション）
- URL: https://learn.microsoft.com/collections/d4y3hkm5p12je2
- API URL（取得はこちら必須）: https://learn.microsoft.com/api/lists/d4y3hkm5p12je2?locale=en-us
- 取得方法: WebFetch（API URL）
- 注目点: 講師主導コース「MS-4005 Craft effective prompts for Microsoft 365 Copilot」の全9モジュール動画版コレクション。モジュール追加・内容更新の検知。プロンプト研修コンテンツのネタ元
- 頻度: 週1回確認（ほぼ静的な学習コンテンツのため変更検知のみ）
- 備考: 2026-07-23 追加（kit 指示）。コレクションページ本体は SPA のため WebFetch では中身が取れない。`/api/lists/<コレクションID>` の JSON なら取得可（2026-07-23 疎通確認済み）

### Power Platform Released Versions
- URL: https://learn.microsoft.com/en-us/power-platform/released-versions/copilotstudio
- 取得方法: WebFetch
- 注目点: Copilot StudioはPower Platform基盤のため、基盤側のバージョン変更が影響する。Power Apps/Power Automate/Copilot Studioの各リージョン展開状況
- 頻度: 週1回確認（火曜）（B-037採用、2026-10-20）
- 備考: 追跡対象は Copilot Studio のページ（URL を索引ページ `released-versions/` から差し替えた）。2026-06-30 の 2026.6.3 以降、10/19 時点で110日新しいビルドが出ていない（本文の「This page is updated each week on Tuesday.」は実態と合わない）。**新しいビルドが出たら毎日確認に戻す。** Copilot Studio の機能変更の検知を本ソースに頼らない（B-037採用、2026-10-20）

### Copilot Studio モデル可用性一覧
- URL（標準ハーネス）: https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-select-agent-model
- URL（Microsoft Copilot ハーネス（旧 GitHub Copilot ハーネス、2026-10-28 改名））:
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-model-availability
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-select-agent-model
- 取得方法: Microsoft Learn MCP → WebFetch。`ms.date` を確認し、動いていたら表を読む
- 注目点: 可用性表の Retired / Default の変化、地域列の追加、experimental / preview からの昇格
- 頻度: 週1回確認（Copilot Cowork の `cowork-models` と同じ日）
- 備考: モデル表は告知より大きく遅れる（9/30 の TC 告知のモデル2件は、10/19 時点でどの表にも未掲載）。表を毎日見ても検知は早くならないので、提供開始の判定は `fetch-flow.md`「一次情報源の『確認済み』基準」の告知の扱いに従う。状態ファイルでは「Copilot Studio モデル可用性一覧」節に記録する（B-035採用、2026-10-20）
  登録 URL の3本も、本文の控え（`state/learn-pages/`）と差分の取り方は「Copilot Studio ライセンス・課金」の備考（B-085）と同じにする。3本とも控えがまだ無いので、採用後の最初のセッションで、確認日でなくても保存する（B-090採用、2026-12-24。実例: `agents-experience/authoring-agent-model-availability` は 12/22 01:04Z に改訂されたが、提供中のモデル数と退役日が前回の記録と同じで、何が変わったかを特定できなかった）

### Microsoft Purview - What's new
- URL: https://learn.microsoft.com/en-us/purview/whats-new
- 取得方法: Microsoft Learn MCP → WebFetch
- 注目点: DLP for Microsoft 365 Copilot の新しい条件・アクション、Copilot Studio エージェントへの適用範囲、Preview から GA への移行
- 頻度: 週1回確認
- 備考: `ai-tools.md` の「Purview によるガバナンス」の一次。`updated_at`・`ms.date` が動いていたら、**月ごとの節の項目数だけを前回と比べ**、数が増えた節だけ本文を読む（過去の月への追記もこれで拾える）。掲載は Copilot・エージェント関連に限る。Copilot 関連の変更は Roadmap と Message Center が先に出すことが多い。状態ファイルでは「Microsoft Purview」節に記録する（B-016採用、2026-10-20）

### Learn 文書の週次突合（Copilot Studio・M365 Copilot）
- URL（目次・この3本に固定）:
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/toc.json
  - https://learn.microsoft.com/en-us/copilot/toc.json
  - https://learn.microsoft.com/en-us/copilot/cowork/toc.json
- 取得方法: curl / WebFetch（toc.json と、各ページの `<meta>` を読む）
- 注目点: What's New・Roadmap・ブログに出ない Learn ページの新設と改訂（課金・モデル・Cowork・管理者統制）
- 頻度: 週1回確認（月曜）
- 備考: 手順は次の4つ（B-074採用、2026-10-20。毎日・docset 全体の突合は重すぎて 10/17 に途絶えたため、週1回・目次に絞った。2026-10-20 時点で2本のリンクは計約670件。目次 URL は B-080・B-084 採用、2026-12-21 で現行の3本に差し替えた）。
  ① 3本の toc.json を `curl` で取り、JSON として読めたときだけ使う（WebFetch の要約は使わない）。`href` を全件取り出す（`items` と `children` を再帰で辿り、目次の URL を基準に相対パスを解決し、`#` と `?` から後ろを落とす）。URL は `https://learn.microsoft.com/en-us/<パス>` の形に揃え（`/en-us/` が無いものには付ける。無い形は 302 で転送される）、重複を除いてから数える。ページ数を記録し、新しい一覧を `LC_ALL=C sort -u` で並べ、`git show HEAD:state/learn-toc/<目次名>.txt`（前回の一覧）と `LC_ALL=C comm` で比べて、前回からの増減（新設・削除）を先に特定する（B-082採用、2026-12-21）
  ② 各ページの `<meta name="updated_at">` と `git_commit_id` を読み、前回の突合以降に動いたページを抜き出す。多数のページが同じ `git_commit_id` で動いたときは一括の再ビルドとして1行にまとめる
  ③ 動いたページのうち、ダイジェストに掲載歴が無いものから本文を読む
  ④ 状態ファイルの「docset 全件突合」節に、ページ数・突合した日・①の新設と削除・改訂されたページを残す。①の比較のあと、目次ごとの一覧を `state/learn-toc/<目次名>.txt`（`microsoft-copilot-studio.txt` / `copilot.txt` / `copilot_cowork.txt`。1行1URL）へ上書きで保存し、コミットに含める。一覧が無い初回は保存だけにする。比べる相手を HEAD の一覧にするのは、セッション開始時の `git fetch origin main --depth=1` で履歴が1コミットに切られ、それより前の版をたどれないため。実施できなかった週は「YYYY-MM-DD スキップ（理由）」と書く（B-082採用、2026-12-21）

---

## メンテナンスノート

- 本ファイルのソース追加・削除時は `fetch-flow.md` 側のフォールバック定義も合わせて更新すること
- **他社 AI 開発ツール（Anthropic / Claude / Cursor / OpenAI / Codex / Devin 等）のソースは本リポジトリには置かない。`kit1132/01_ai-news-Master` の担当。**
  - 2026-07-26 修正。旧記載は「他社ツールのソースは別ファイルに分離済み」という趣旨だったが、**その分離先ファイルは作成されないまま残っていた**。
    分離先が存在しないため生成エージェントが「AI系ツールも自分の担当」と解釈し続け、直近10ファイル中7ファイルで先頭 H2 が「AI開発ツール」になっていた。
    **分離先ファイルを新たに作る必要はない。他社ツールは 01 のリポジトリが既に担当している**
  - 本ファイルに登録されているソースは全て Microsoft エコシステム。他社ツールのソースをここに追加しないこと
