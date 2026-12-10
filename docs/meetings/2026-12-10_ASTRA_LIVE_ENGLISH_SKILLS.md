# Astra × GPT-Live 英文教學 Skills｜累積會議紀錄

建立日期：2026-12-10（台灣時間）
研究代號：ALS（Astra–Live Skills；本輪命名，非產品名稱）
本檔為新方案唯一累積會議及階段交握主檔。後續只追加，不覆寫歷史決議；必要的資料檔以原ID引用，不另造平行權威。

## 01｜ALS-R00｜新教學方案啟動與研究契約

### 使用者決議與前案隔離

使用者提出：不依照舊有單元授課，將舊資源統計、封裝成Skills，分課程交GPT-Live上課，由GPT高階推理（使用者稱Astra）推導完整機制；核准下一輪，要求重新撰寫會議紀錄以及每一段交握。

- 舊累積會議：docs/meetings/2026-12-04_PERSONAL_TUTOR_01_02.md，截至第69節，head bf4d66124ed77523978311cc33b977d9e9a2f207，blob 09ca281dd65f0a05fceef4ccc516b73961414d53，前CI [{"id":48546101601,"status":"completed","conclusion":"success"}]。不修改舊文件。
- 原V2研究版本 bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE；V1原始教材、來源ID、已驗證內容 KEEP。EDU01–05的有界研究、20候選節點/27依賴及F01/F02保留為參考，不直接當作新課綱或新學習限制。ELAI不續跑。PT-R58正式啟用門檻不因新方案而撤銷。
- 新方案採「能力與語言功能優先」，不以Unit01–24作必經順序；也不將20個候選節點機械改成20堂課。語言標準、真實使用資料、教育研究、學習者證據共同決定課程。
- 核心目的：以現有Live作真實語音教學，而不是重造語音模型、網站、固定判分引擎。初期採用人工交握課程包與課後紀錄，無新增付費API、無自動串接、無新UI。
- Skills此處首先指可攜式教學指令＋必要素材＋來源與驗收的封裝；原生安裝及Live是否能自動載入須實機證實。Astra是預定的研究/推理角色，本輪實際由本對話GPT-6.2與本地確定性統計完成，未取得獨立Astra執行身分。不得宣稱Astra或Live已自動執行。
- 分工：使用者批准方向/正式教材與教學試行；研究模型提出統計、課綱、策略與稽核；Live依核准課程執行語音教學；確定性工具保存來源、統計與學習證據。研究模型自我稽核不冒充獨立專家審查。
- 教學內容從Pre-A1至A1，再以A1+作專案內橋接描述，A2僅作終點與覆蓋對照，正式A2啟用仍鎖定；不把A1+或Pre-A1當成資料中不存在的EGP/EVP級別，須以官方能力描述及實際證據界定。

### 七階段主線（暫定名稱；數量不等於課堂數）

| 階段 | 核心工作 | 可交握成果 | 驗收/停止條件 |
|---|---|---|---|
| ALS-R01 | 原始資源統計 | 來源身分、分母、分級/詞義/語塊/功能統計、缺件 | 不混合來源列/詞形/語意；未取原文不得填造 |
| ALS-R02 | 語言使用功能及能力萃取 | CEFR/YLE能力對照、來源ID、實際語言功能、理解/產出區分 | 每項可追溯；不照搬舊Unit順序；缺口標記 |
| ALS-R03 | 先備與難度推導 | 可平行學習/必要先備/可由chunk提前使用、候選課程路徑 | 不以全節點掌握作普遍先備；跨級邊界核驗 |
| ALS-R04 | 教學方法匹配 | Teacher Core與可重用方法的教學契約、研究來源與可觀察成效 | 語音互動/文字/實物適配；研究與設計假設分開 |
| ALS-R05 | 分課與課綱 | 候選課程清單、每課目標、先備、素材、課後證據、覆蓋矩陣 | 無來源的內容不得正式准入；不預設課堂數/固定比例 |
| ALS-R06 | Skills 封裝與Live試教 | Teacher Core、必要方法、單課最小包、載入實測及一次實際教學紀錄 | Live產品相容性先驗；未試教不宣稱效果；人工交握先行 |
| ALS-R07 | 課後分析與持續改善 | 原始回答/支援/獨立表現/再測證據；下課選擇與修訂紀錄 | 無證據不宣稱掌握；不必要的軟體工作停止 |

每階段開始鎖定輸入與版本，結束記錄實際輸出、原始來源、分母與測試結果、未驗/阻塞、保留項目、是否需使用者操作、NEXT_RESUME_TASK。若只是候選設計不得標正式完成；若具備下一階段所有輸入才續跑。不要為了報告引入新一輪無關技術開發。正式啟用/教材更改須依原專案核准政策。

### 固定交握欄位（每一段）

TASK_ID / OBJECTIVE / INPUTS_AND_VERSION / ACTUAL_WORK / OUTPUTS / ACCEPTANCE_EVIDENCE / LIMITATIONS / STATUS / KEEP_OR_CHANGE / REQUIRED_OPERATOR_ACTION / NEXT_RESUME_TASK。跨對話優先回讀本檔最新一節，核對已完成內容後續跑。不得將候選當完成或自動補造缺失數字。

## 02｜ALS-R01A｜第一批原始語言資源統計

實際讀取本對話掛載的三份原始Excel主工作表（直接解讀xlsx XML中的儲存值、共享字串與非空主欄；不改原檔），兩份Chunks JSON。以下均為實際重算，非重新發明課綱。原始語料列與教學能力/學習成果不能等同。

| 來源 | 全量有效記錄 | A1 | A2 | 說明 |
|---|---:|---:|---:|---|
| EGP Data | 1222 | 109 | 291 | 去除級別標籤前後空白後計數；原A2=290+1含空白，B1=336+2含空白 |
| EVP total(15696) | 15696 | 784 | 1594 | 詞彙/詞義來源列，不是不同單字 |
| chunks.json | 4546 | 78 | 269 | 來源候選列 |
| chunks_generator_safe.json | 3522 | 76 | 243 | 既有generator-safe標記；不代表已學或Live適用 |
| NGSL+SFI, SFI adj | 31240 | N/A | N/A | 非空Lemma；80829表頭後物理列含49589無Lemma列，去空白與casefold後31239不同Lemma字串 |

EGP正規化級別分布 A1=109, A2=291, B1=338, B2=243, C1=129, C2=112。原值保留；正規化僅統計用。EVP A1=784, A2=1594, B1=2937, B2=4164, C1=2410, C2=3807。A1 Base Word trim/casefold不同字串643，A2=1269，A1與A2聯集1721（交集191），不是語言學lemma或實際應學詞義數。EVP A1 Topic 306/784空白，不可當主題無關。EGP A1 15個SuperCategory：ADJECTIVES5、ADVERBS16、CLAUSES8、CONJUNCTIONS7、DETERMINERS12、FUTURE2、MODALITY12、NEGATION3、NOUNS13、PAST2、PREPOSITIONS2、PRESENT6、PRONOUNS9、QUESTIONS1、VERBS11。不能把類別數直接當成課次或頻率。
NGSL Wordlist原欄：1 - NGSL 2809、2 - Sup 47、3 - NAWL 955、空白27429；空白不等於零頻率/低頻，SFI及詞頻定義後續再核對，不直接分CEFR。
safe chunks A1有76列/72不同normalized_chunk，A2 243列/227不同normalized_chunk；原chunks同級不同字串72/227，不能由此推定意義或等價組完全相同。A1 safe usage_class：general_phrase39、time_phrase11、compound_noun8、greeting5、social_expression3、phrasal_verb3、discourse_marker2、request_expression2、compound_adjective1、prepositional_phrase1、daily_routine1。frequency_proxy_score不當作真實語料頻率。EVP與派生Chunks來源相關，不能加總成新增詞彙。

### 來源身分與尚未取得的證據

| 檔案 | SHA256 |
|---|---|
| English Grammar Profile Online.xlsx | 2d3f59db3192e322fc2308cae780ac389e1cf72f95c4cbdeaa087598a08bef36 |
| English Vocabulary Profile Online.xlsx | 5195153bc1d3da3ef1a9d8c94f049a95bd3460174a828e015f8d6629943c1e15 |
| NGSL+with+SFI+(31K).xlsx | 6d0da411fb88ee5577d11e72a368c717b9bce088590f6ae34e2d8d148afe6bf3 |
| chunks.json | 2f606603d027d50bd6dd09cb8a6e20d6dbea91087a7a714062a3244d37e1341c |
| chunks_generator_safe.json | 601790d619f0951e9a29328f4ae177aa53ea8dba399e08771624d9adb026db02 |

KET99 本輪重新讀取main的 final_validation_result.json（blob fd2544fc7c93bba3a12460ed0925f73e8954287d）：99來源、64798字幕片段，raw_srt_committed=false。這是歷史驗收索引，不是本輪正文統計。RAZ A–W、KET四技能、親子英文、故事及各Unit可用語料正文尚未整批核對；不因未取得就推定不存在。先定位私有原文，僅萃取必要統計，避免重複上傳與完整著作內容公開。Unit01–05、Reader360歷史成果作素材候選，不把既有單元排序當新課綱。

### 本段交握

TASK_ID = ALS-R01A
OBJECTIVE = 凍結新方案及建立可重現的第一批語言統計
ACTUAL_WORK = 5原始檔實際讀取統計 + KET99歷史驗收索引回讀
OUTPUTS = 本累積紀錄01–02節；原始檔SHA256與各分母
ACCEPTANCE_EVIDENCE = EGP/EVP正規化分級加總一致、Chunks逐列統計、NGSL非空Lemma統計；非完整教學能力覆蓋驗收
LIMITATIONS = RAZ/KET原文與四技能語料尚未統計；未執行獨立Astra、Live試教、正式課綱或Skills封裝
STATUS = R00_COMPLETE_SCOPED / R01_PARTIAL
KEEP_OR_CHANGE = 舊V1/V2/原會議不改；新方案唯一會議檔；尚無教材或程式修改
REQUIRED_OPERATOR_ACTION = NONE（除非下一段發現必要私有原文無法取得）
NEXT_RESUME_TASK = ALS-R01B_UsageCorpusAndTeachingEvidenceStatistics
NEXT_SCOPE = 優先讀取既有RAZ/KET教學來源與Current360/Spoken360/Pattern360等實際語料的可取得正文，統計語言功能/句型/詞彙搭配及教學方式，保留來源ID/頁碼/字幕時間戳與分母；不再重算本段已核對的五檔。若原文缺件，精準記錄並以已取得資料完成有界研究，不把歷史索引當正文。完成R01後才開始R02功能萃取，不新增題庫、不預先決定幾堂課。
MAINLINE_DISTANCE = 7個原定研究階段尚未全部結案（R01進行中），非百分比或時間預估
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE
