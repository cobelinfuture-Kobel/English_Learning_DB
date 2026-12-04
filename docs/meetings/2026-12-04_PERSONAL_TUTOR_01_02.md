# English Grammar A1｜個人導師 01／02 會議紀錄

- 紀錄日期：2026-12-04（Asia/Taipei）
- 範圍：個人導師_01、個人導師_02；Unit01 Canonical23 教材輸出及驗收
- 版本：V0.1（可核實部分）
- 完整性：PARTIAL_SOURCE_COVERAGE；個人導師_01 完整逐輪原文未取得；本次續跑對話可直接閱讀，但舊對話與標題對應仍待核對。不得宣稱兩個對話全量已完成。
- 本檔為決策與驗收紀錄，非教材、非新 canonical authority、非正式發布核准。
- 本輪只允許此 Markdown 文件；不改教材、資料庫、renderer、PR #741 或其他單元。不提交 private runtime、答案、PDF、ZIP。

## 1. 個人導師_01：已取得的交握及可核實決策

原始完整對話未取得。本節區分已回讀的正式治理及 PR 證據與待補原文，不替使用者補造發言、時間或核准。

| ID | 事項 | 決策／依據 | 狀態 |
| --- | --- | --- | --- |
| PT01-01 | 教學總綱 | 有教育研究依據、CEFR／Cambridge 能力標準、教學順序與可驗證成果；AI 可主動提案，須有可追溯依據，不可自行發明個人教育體系。依專案總綱與正式治理。 | 既有專案契約 |
| PT01-02 | GPT-6.2 常設授權 | 2026-12-02 核准 Unit01–24 後續 review/revision；原 GPT-5.6 證據保留，受影響的模型 pin 必須依契約遷移；授權不等於發布或 A2 unlock。見治理文件第9節、AGENTS.md。 | 已核准、已寫入治理 |
| PT01-03 | Unit01 Canonical23 | PR #741 說明記錄 23 個 PF04 冠詞位置、18 個既有 item ID；明示 first mention，隔離目標答案提示，Bedroom 一題省略沒有場景支持的 tree relation。保留 PF05 prior-reference evidence、選項、scoring、selection。 | 已實作；原始逐輪核准文字待補 |
| PT01-04 | 初次 CI | head c7c1fd006bac47233a9d6209438ca57c12391d99；CI 46834886682，401 passed、0 failed。 | 歷史 PASS；非目前 head |
| PT01-05 | 成品檢查 | 23/23 修訂、217/217 非修訂題、12 HTML + 12 PDF、240 題、39頁。舊紀錄明示只屬 targeted archive projection acceptance，不是 fresh selector 或獨立人工驗收。 | 成品歷史 PASS；正式路徑待驗 |
| PT01-06 | 原始對話補錄 | 需完整原文才能核對所有需求、AI 提案、使用者核准與時間順序。 | PENDING_SOURCE |

正式來源：
- [English Grammar Project Governance](../governance/ENGLISH_GRAMMAR_PROJECT_GOVERNANCE.md) 第9節；Authorization ID A1FS-V1-U01-U24-GPT62-OPERATOR-20261202。
- [AGENTS.md](../../AGENTS.md)
- [PR #741](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741)
- [初次 Canonical23 證據](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7338596133)
- [CI 46834886682](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/46834886682)

## 2. 個人導師_02：本次可見續跑對話（標題歸屬待核對）

以下依本對話可見順序記錄，不虛構各輪的發言時間。使用者提供 PR #741 進度及 Review ZIP，要求自行查 Drive，後續多次「下一輪」，並上傳 Windows 結果要求檢查。這些是執行與續跑指示，不等同於人工教材發布核准。

| ID | 使用者需求／執行 | 結果／決策 | 狀態 |
| --- | --- | --- | --- |
| PT02-01 | 檢查 Canonical23 Review ZIP | 12/12 HTML/PDF、240 題、39頁；738/738 HTML/PDF 文字檢查；23/23 冠詞位置。當時缺原始 217 題比較及正式 replay。 | 成品檢查 PASS |
| PT02-02 | 使用者指定 English_Learning_DB Drive 根目錄，自行檢查是否有 Replay | 找到 D0、474 題庫、3805 sentence pool；初次只搜尋檔名，未發現 Replay。 | 搜尋 PARTIAL |
| PT02-03 | 續跑原始資料恢復 | D0 ZIP 內含 R4 JSON、disposable R2R2 SQLite、容量報告及原始教材；R4 SHA 一致、SQLite integrity ok、474 catalog / 240 blueprint。原始 217/217 HTML 及 PDF card text 不變，23/23 correct_answer 與 accepted_texts 一致，7 未受影響 PDF byte-identical。 | 恢復及比較 PASS |
| PT02-04 | 續跑正式 renderer | ChatGPT 環境 Git clone DNS blocker；交付 Windows 本機驗收包，以已驗收的 R4 重印、不重新選題。 | 本機執行移交 |
| PT02-05 | 使用者上傳 ExactHead Result ZIP，要求檢查 | renderer exit 0、12 HTML/PDF、39頁、23/23 修訂；實際 gate FAIL：214/217 未修訂題、237/240 PDF card text、0/12 normalized full HTML。 | 歷史 FAIL，保留失敗證據 |
| PT02-06 | 定位非預期變更 | F01 Q05/Q10/Q15 新增 apple/bed/cat Speaking examples；12 Forms 缺最後場景 CSS；F01/F02 最後一頁只 Q20，F03 Q19–20，而基準三份皆 Q16–20。暫存 HTML 恢復後 12/12 一致，並非正式 PDF PASS。 | 根因定位 PASS |
| PT02-07 | 再次續跑 FullFix | 追查 PR #519：真正原因是先前驗收包呼叫 bare R1，繞過 R2R1 / R1B-R1 既有跨題提示 sanitizer 及分頁保護。不是要重新寫課程或第二套 renderer。 | 已確認 |
| PT02-08 | 修復驗收入口 | PR #741 head 9c5e90dc1abd6cd5079843bd1eb4fea6fcd5dcf4；R2R1 加 --canonical23-accepted-replay，限定原始 R4 SHA，重用既有 presentation chain；保留原 database/fresh selector 模式。新增2個 focused regressions。 | 已提交；最新 CI PASS |
| PT02-09 | 新版驗收包 | U01_Canonical23_Windows_Reacceptance_R2R1.zip；增加 manifest provenance、逐頁題號分布 gate，不只看總頁數；新版實際 Windows Result ZIP 尚未回傳。 | PENDING_OPERATOR_RESULT |
| PT02-10 | 使用者要求補寫兩個對話會議紀錄 | 本文件只保存已取得內容；不將缺少原文視作完整會議紀錄，不混入教材 PR。 | PARTIAL_SOURCE_COVERAGE |

驗收來源：
- [Review ZIP 獨立驗收](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7339043743)
- [D0/R4 原始來源恢復及 scoring 核對](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7339233180)
- [Windows exact-head 歷史 FAIL](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7339869766)
- [R2R1 修復紀錄](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7340187905)
- [歷史 R2R2 驗收 PR #519](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/519)
- [最新 Commit](https://github.com/cobelinfuture-Kobel/English_Learning_DB/commit/9c5e90dc1abd6cd5079843bd1eb4fea6fcd5dcf4)
- [最新 CI 46846229598](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/46846229598)：job 143339108857 原始 logs 回讀 403 passed in 101.43s、CI_PYTEST_STATUS=PASS；head 一致。
- 原始 D0 ZIP SHA256 95a4dc57e78936809103a19f868399e910d26b7709bfcd553cbb78d3d47aae50；R4 JSON SHA256 bbef3d8aa0960f9c6db370e2f1733377cc04be988bb1977fa6504c8b2fb52db7。
- Canonical23 Review ZIP SHA256 7faf321af0cea0cec91dd257fc0c989910c4a3b454be4cdf750841878bdbc03a。
- 不在 GitHub 發布 private artifacts 或答案。

## 3. 跨單元改善登錄（AI 提案，非新增正式核准）

| ID | 改善原則 | 驗收方式 | 狀態 |
| --- | --- | --- | --- |
| PT-G01 | 已核准教材優先保留，只修有證據的缺陷。 | 版本／位置／原文／修訂／其他位置不變證明 | 既有治理支持 |
| PT-G02 | 目標冠詞答案不得從同題示範直接洩漏；known reference 仍需必要前文。 | 依 task family 檢查 first mention / known reference，答案與 scoring contract 核對 | Unit01 已實作；其他單元不自動套用 |
| PT-G03 | 防止跨題示範洩漏，保留原核准支援程度；不能全域移除合法示範。 | 前後題關係、例句與 token answer signature、正負回歸 | Unit01 既有 wrapper；泛化待個別驗證 |
| PT-G04 | 生成路徑要核對完整入口與 wrapper，不只驗證底層函式。 | exact-head、來源 SHA、正式入口、manifest、成品逐題比對 | Unit01 已修入口 |
| PT-G05 | PDF 頁數相同不代表版面一致。 | 逐頁題號、實際頁面視覺、文字邊界、既有分頁缺陷回歸 | Unit01 新驗收包已加入；新版 output pending |
| PT-G06 | CI、既有資料重印、fresh selector、人工驗收為不同證據。 | 狀態分列；不可用舊 PASS 冒充新版本 PASS，不假造 learner outcome | 既有治理支持 |
| PT-G07 | 主動搜資料先查已知封存包內容，而非只搜檔名。 | manifest、SHA、ZIP inventory；已取得資料不要求使用者重傳 | 作業改善提案 |
| PT-G08 | 會議紀錄持續累積；保留失敗、反證及已更正決策。 | ID、來源、核准狀態、版本、驗收、後續；新紀錄不覆蓋舊失敗 | 本次使用者要求；格式為 AI 提案 |

## 4. 狀態、未完成事項與交握

- PR #741 = OPEN / DRAFT / NOT_MERGED（本次 live 回讀）。
- 最新 CI = 403/403 PASS。此前 401/401 是歷史 head，不混用。
- R2R1 exact-head 實際成品回傳、逐頁比對及最終人工核准未完成。
- Fresh R2R2 selector 未在本輪重跑；不得宣告新的 runtime proof。
- 474/3805、canonical identities、選項/scoring、Unit02–24、A2 鎖定；本紀錄沒有改動上述任何 authority。
- 教學研究證據需回到原對話及正式來源核對；本檔不宣稱已補齊外部文獻。
- 會議紀錄本身：PARTIAL_SOURCE_COVERAGE；待取得「個人導師_01」完整對話及確認「個人導師_02」標題與可見續跑內容的完整範圍後補寫，不以 PR 摘要取代原文。

NEXT_SHORT_STEP（教材主線不變）：U01_Canonical23_R2R1_ExactHeadResultReadback_Then_FinalAcceptanceAndMerge。
本紀錄補全工作與教材主線分離，不額外阻擋已核准的 Windows 驗收。
