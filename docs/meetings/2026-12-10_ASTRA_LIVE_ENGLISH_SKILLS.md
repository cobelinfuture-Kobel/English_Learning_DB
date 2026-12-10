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


## 03｜ALS-R01B｜語言使用語料與既有教學證據統計

### 範圍與來源分層

使用者「下一輪」。延續第02節，不重算EGP/EVP/NGSL/Chunks，不重新建立V1課程，不新增題庫/程式/Skills，不重跑18題。前文件head 6cf38310111faa54cd95680f107df16c75f48497，CI [{"id":48552051804,"status":"completed","conclusion":"success"}]；原研究head bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE；PR749 OPEN unmerged。本輪以實際可取得正文、既有歷史報告、歷史來源索引三層分開統計；由本對話GPT-6.2及確定性工具完成，非獨立Astra或Live實測。

### A. Unit04 Pattern360及其內附Current360正文：全量統計

原檔 Unit04_Pattern360_360(1).json，Project/Library file_0000000037ac8207bbec4cf512fe01cb（原檔大小metadata 566928）；原始bytes materialization未獲授權，未重算原始檔hash。Files直接分17段完整讀取1–16692行，無缺行，拼接JSON成功解析。schema a1fs.v1.u04.reader360.pattern_sentence_family_reader.v1，revision GPT5_6_SOL_PATTERN360_READER_FULL_E001_E360_V1，原status FULL_STAGING_E001_E360_NOT_RUNTIME_CONSUMABLE。只作歷史研究語料，不改正式准入。360個unique source_episode_id、360個不同passage字串、36 micro-scene、12 life_domain各30；108 effective_base與252 extension；原Current360 passage保留於同一JSON，不能再視為獨立語料相加。未重新逐篇比對最新Current360 PDF或最新正式main。

| 原pattern family | 有該family條目 | 英文表達列 |
|---|---:|---:|
| A SCENE_DESCRIPTION | 360 | 389 |
| B POSSESSIVE_OR_PERSONAL_DESCRIPTION | 360 | 366 |
| C WHERE_QA | 360 | 720 |
| D CONFIRMATION_QA | 360 | 720 |
| E THOUGHT_OR_UNCERTAINTY | 360 | 360 |
| F ACTION_PLUS_LOCATION | 360 | 360 |
| G CONTRAST_OR_COMPARISON | 360 | 720 |
| 合計 | 2520 family-entry incidences | 3635 |

英文表達trim+lower字串去重1642（不是語義等價群）；passages按/[a-z]+(?:'[a-z]+)?/g且lower統計10801 token/449 type，patterns 25551 token/363 type；姓名、屈折、所有格與縮寫仍在，非EVP義項/lemma/學習詞彙。原標註target_relations出現於episode的多標籤計數：on264、near187、inside160、under155、between121、behind100、at56、in40；分母360 episodes，不能加總成360或當真實日常頻率。原12 domain為HOME/CLASSROOM/SCHOOL/PARK/SHOP/TRANSPORT/PUBLIC_PLACE/FOOD/CLOTHES/TOYS/ANIMALS/DAILY_ROUTINE。原始標註示例PROBLEM_SOLUTION33、FINDING_SOMETHING21、PICTURE_OBSERVATION10；只引原標籤，不當獨立語言功能驗收。E001 Family C Where are his shoes? / They're near the door. 與D確認、E想法、G選擇可提供多種口語互動種子；不是老師必須逐條朗讀的課程。此360篇為位置導向選材，不能用其BE/介系詞頻率推斷一般A1課程排序。

### B. Unit05 Spoken360 真實正文：全量可讀文字統計

Drive直接fetch https://drive.google.com/file/d/1iTd3DZPP3045huOdPfl3q_25yzWszwcj/view?usp=drivesdk ，title unit05_spoken360_cards_60p.pdf，modified 2026-09-26T08:28:36.271Z。取得118167字符的完整可讀文字，移除重複頁眉後依Card與Episode ID解析，360/360順序一致U05-NEB-E001–E360，每卡6輪，共2160個speaker turns、1846個trim/lower不同turn字串、14381英文token、526不同詞形（與A同token規則）。359個interaction trigger字串（TWO_BUSES_NEAR_STATION重複2次）；trigger是場景標籤不是359種能力。直接計數帶問號的turn=0/2160、帶問號card=0/360；不能推斷所有句子語用上均無詢問，也不否定此教材的描述/應答/肯否定價值，但目前版本不能單靠scripted dialogue證明學生主動提問、澄清及自由對話能力已覆蓋。E001 SCHOOL_READINESS_REMINDER等既有自然場景適用Live角色互動候選；需重新設計有資訊缺口的教師互動方法，而不是另造360篇。未取得獨立Unit04 Spoken360正文或最新正式版本對照；本次PDF為Drive可讀文字解析，非原始bytes hash/逐頁視覺驗收。

### C. RAZ A–W：既有全級歷史報告 + 實際原始抽取樣本

Drive定位 https://drive.google.com/drive/folders/15P1dahD12t9Hsht1cPKIEj8K0oPc6Noz ，列出全部23級目錄；derived/reports中重新取得實際JSON bytes並parse：
- raz_aw_normalized_count_reconciliation.json（Drive 1DM2QxjpooU_a_2H-whiCxGYObEZZ44GM，SHA256 52cb012202889ba07950a8d56fc08d82d5bad94de7e3e582e459af7914e34f77，RAZ-AW-S3C1 status PASS）及raz_aw_enriched_count_reconciliation.json（Drive 1qL1gxZw33nD7yBYupyx84X4wS6g8_Z3y，SHA256 4f949939bd85125ef4ae2e60782263a3ec33f929c87bffc28fd8f6c930ee8b81，RAZ-AW-S3D1 status PASS）。實際重加總23級均一致：1959本、201993句子列、22632 page units、19332 reuse units，enriched units=41964（page+reuse，不能再加為新句子）。A–F 566本/7487句/4925頁/2010reuse；A–I 830本/15818句/7957頁/4690reuse。為既有歷史驗收報告分母，非本輪201993逐句語意/權威審查或全庫當前可讀性。RAZ等級不直接等同CEFR。
- 原run_summary.json（Drive 1fVFcTLHxzlkwnyLWsuPmD7uc7xYeMR99，SHA256 1e8948dd7866058ac0b3292c46a24b4bd182ea8a3ab85ee0065a55b3b833c0ed）是2026-06-25失敗批次：success0/failed290/skipped10，不能代替全級成功清單。raz_tagging_summary.json（Drive 1VSvFfp9iMFbczA2Y034HOZ6yh0Dtw33e，SHA256 d0b0b2220ff97116de5f58d57b99b063f3167d636f14f7bbb41eb24644fd2231）只涵蓋Level I 88本/3341句/1087頁/1000reuse/2627 warnings，不能擴稱A–W語義驗收。
- 直接讀取Level A三本原始audio timeline extraction JSON：book7 My Dog（Drive 1JTokFhucFCpI1NJFUWtq5KfWDbFl6d1j；SHA256 13c536783353b4a66980747f02961c1eab21fe7e84f5a42e080ee9fc5d819c0e），book11 My Room（Drive 1KhGevFCvggEA1Zn5TfwZdso-uPlDHlhf；SHA256 7bc8905cbab77b3de2dba1a36037ffb71e594d534b945e27b5c1f8cc71b64ee6），book12 My Hair（Drive 1iV_pcYdS7O8Ahd0RKrmqtjQ08AuqzTIB；SHA256 37cb9d6a73ff7de97e8397aa1199edb8c63814fd8a3a87b1c7d64447b1c37643）。均8個story page 3–10、各8句、總24 unique candidate IDs、原word_count加總98、24/24 cue_end_ms>cue_start_ms、原summary皆8 valid timings；皆candidate_only/not_promoted/pending，無multi-sentence page/reuse unit；音訊本身未播放，不聲稱聲學/時間對齊已驗。實際句型種子為能力描述my dog can、物品介紹here is my、外觀my hair is；只保留來源ID與功能統計，不上傳原文到repo。樣本是三本便利抽樣，不外推RAZ全級句型分布。RAZ A–I適合後續有界初階語言功能探索，不把此分段定為正式級別。

### D. KET四技能教學方法：實讀四份既有知識化報告＋兩份原始TXT

| 來源報告 | 實際ID／分類計數 | 歷史來源範圍（本輪未全讀原SRT） |
|---|---:|---|
| KET口語SRT知識化試驗報告.md | 28 unique SPK IDs | 導學+8課 |
| KET閱讀SRT知識化試驗報告.md | 35 unique Rn-nn IDs | 導學+10課，報告8308 cues |
| KET寫作SRT知識化試驗報告.md | 48 unique KW IDs | 導學+6課 |
| KET聽力SRT知識化試驗報告.md | 10跨Part技能家族 | 導學+10課，報告L3 SRT空檔 |

4份報告原始bytes SHA256依序：96e62e729d215c6b6f4ebb8a01446205b9cb8a5fef3c93501956443b369292a3、05f3f9a9d0c967783eb160519d8ccb7bff39ffdeaf3f7c208c8b64d3be014da8、f04cf2676891281cf1d77f3319d6686ebf9f26832802d9630c81f49405ab7ae9、b9b66709660d00509b2ff735e9ab71cef8922b110b0c02fd185ea2e2ed801dda。前三項是報告所列原子ID，聽力是粗粒度技能家族，禁止相加成121個等價原子能力或全部正式准入。全部來源為既有衍生研究，不是官方考試規範或本輪重新驗證全部引用。
- SPK-07/08/09/10/11/12/13/19/24/25/26：辨識問題、要求重複、相關回答、完整句訓練、一步延伸、理由與人時地、可理解語音、回應同伴、交棒與輪流。例SPK-11原source P01 12:52–15:30；SPK-25 P05 18:00–22:30；這些時間碼屬報告記錄，本輪未回聽。固定兩句或10–15秒是教師鷹架，不是自由口語硬規則；ART不是官方術語。
- R1-01/02/03/04、R2-05、R3-04/05/07：文本類型、溝通目的、資訊提取、指涉、證據定位、主旨/細節、上下文猜詞。KW-101/103/105/201/203/401/501：讀者目的、資訊完整性、連貫、指涉與事件順序；正式KET字數/評分等只作A2終點參考。
- 聽力10家族：任務理解、聽前預測、定位、語篇訊號、同義改寫、干擾排除、工作記憶、第二遍檢查、書寫支援、後設學習。語音聲學、連讀弱讀、原始音訊與完整題本仍缺，不能將試題策略當完整聽力發展。
- 實讀原始[P10]KET聽力L1.ai-zh.txt 1015行（SHA256 c2bec6de482c0c59668054a3845383bbe92c844a04a6b91cd0f97258d54b83ba），原行193、199、202、204支持畫關鍵詞/預測/圖片判別，263、276、285、290支持選擇/標記/第二遍檢查；全文字串出現行數畫關鍵5、預測9、第二遍7、標記11，非獨立教學事件數。實讀[P21]KET寫作L1.ai-zh.txt 768行（SHA256 e0cafb2c8bc5e921f8fafd9500a5c33eb01c0cbda27f9ae5753a9bc98ef6c06f），40、56–89、103–110等原行支持內容/讀者/相關性，relevant3行、fully3行、讀者3行，非獨立能力數；兩份TXT無時間碼，來源保留行號、ASR文字不自動校正為權威例句。其他四技能SRT/音訊未全文核對。KET99 Drive精確搜尋未命中，保留R01A之99份/64798 cues歷史索引，正文未取得，不宣稱重新抽取或缺失。

### E. 對新Skills的研究意義（候選，不是新課綱）

1. 語料統計顯示「語言資產很多」但「可自由互動的功能覆蓋」與素材數不同。Pattern360位置/問答密集；Unit05 Spoken360大量完整陳述及回應，帶問號的turn為零，需在Teacher Core/Method Skills加入真實提問、澄清、資訊交換、輪流，不是再生固定台詞。
2. RAZ三本展示語塊+替換與圖文/聽讀結合的來源，可先練理解/自主提取，再由研究模型推導語言功能及組合，不強制先完整學冠詞/代名詞/BE/can單元。樣本有限、語料出現不等於教學優先級。
3. KET報告保留教學方法與能力證據來源，區分日常初階可移植策略、需先備後才可教的A2技能、純考試操作，避免提前引入固定答題字數/考試時間/套話。
4. 不等RAZ全20萬句重審或KET99全部字幕重新取得才前進；進R02採已有有界證據，保留缺口，需要時精準補取，不宣稱全庫完整。

### 本段交握

TASK_ID = ALS-R01B
OBJECTIVE = 量化已有使用語料與四技能教學證據，區別來源容量、功能、可重用教學方法
INPUTS_AND_VERSION = 上述實讀資料/來源ID、原ALS-R01A保持；前會議commit與CI已核對
ACTUAL_WORK = Pattern360全16692行、360 passages與3635表達；Unit05 Spoken360全360 cards/2160 turns；RAZ兩份全級歷史reconciliation重加總與3本24句原始抽取；4份KET報告與2份TXT
OUTPUTS = 本會議03節及分母、來源ID、原始bytes SHA256（可取得者）、缺口與教學研究意義
ACCEPTANCE_EVIDENCE = 360 unique episodes/2520 family-entry/3635 lines；360 unique cards/6 turns each/2160 turns；RAZ 23級逐欄合計與兩份報告一致；24 candidate IDs/24有效時間範圍；KET報告ID計數與兩份TXT原行定位
LIMITATIONS = 未全量RAZ正文與音訊、KET99原文、其他四技能原字幕、獨立Unit04 Spoken360及最新main教材對照；Pattern360為staging；來源內容/教學方法分類未獨立審查；無獨立Astra、無Live試教
STATUS = ALS-R01_COMPLETE_SCOPED_WITH_RETAINED_GAPS（完成來源統計研究里程碑，不是全庫覆蓋完成）
KEEP_OR_CHANGE = V1、原V2、原會議與既有原始來源不改；無新正式題庫、無新增程式、無新Skills
REQUIRED_OPERATOR_ACTION = NONE
NEXT_RESUME_TASK = ALS-R02_LanguageFunctionAndCapabilityExtraction
NEXT_SCOPE = 以已有CEFR/YLE標準研究、EGP/EVP/Chunks及本輪實際語料/教學策略提取可追溯的語言功能與能力；按理解/自主產出/互動與必要語言構件分類，先核對官方能力描述再定能力範圍；標記初階與A2終點、語料缺口、不確定性，不沿用Unit順序、不另造數百節點、不先定課數。研究模型使用本對話身分；若需真正獨立Astra另行以可用產品模式實測，不能冒稱已調用。R02完成才進R03先備/順序推導。
MAINLINE_DISTANCE = 6（R02–R07尚未結案；不是產品進度百分比）
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE


## 04｜ALS-R02｜Language Function and Capability Extraction

### 原主線與正式來源

前文件head af7b499f672b74fc45ea02f9c09735668bf27ea1，CI 48554754847 SUCCESS，PR749未合併；原V2 research bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE。使用者續跑；不修改舊Unit、舊會議、原始資料，不增加正式題目或Skills。研究主體以語言活動為先；EGP形式、EVP詞義、Chunks為語言構件，而非上課順序。
- C = Council of Europe, CEFR Companion Volume 2020，https://rm.coe.int/cefr-companion-volume-with-new-descriptors-2020/16809ea0d4#page=40 。本輪實際核對頁48、62、72的表格文字及頁面截圖：口語理解、產出、互動。第89頁clarification及第93頁relaying specific information透過文件文字核對，兩頁截圖工具未成功。CEFR四類活動reception, production, interaction, mediation；另有語言、社會語言與語用能力。Pre-A1已有固定式個人問答；A1可用簡短片語且互動允許重述；A2短對話與連續表達，不要求持續自由長對話。C89區分A1表示不理解與A2簡單要求重複/澄清，不能提前聲稱完整A2能力。頁碼為原印刷頁。
- S = Cambridge Pre A1 Starters 官方說明：https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/starters/ ；M = A1 Movers：https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/movers/ ；F = A2 Flyers：https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/flyers/ 。均實讀各頁What ... can help children learn to do。S/M/F為年齡適合的測評能力參考，非完整CEFR量表、非官方授課順序。A2仍只作終點，不解鎖。A1+暫不另設級別，留R03定義橋接證據。
- 本輪實讀原EGP Data工作表109筆A1的Guideword/Can-do欄、選定EVP A1義項的Base Word/Guideword/POS、generator-safe A1功能性Chunks；沿用R01A原始檔身份。以下EGP、EVP數字為實際Excel工作表列號（含表頭），不是官方descriptor ID；EGP來源原id仍可由列定位，EVP同詞多義不合併。KET四技能報告本輪重讀相關SPK/R/KW條目；屬既有教師知識化成果而非CEFR標準；實際RAZ候選與Pattern/Spoken來源取自R01B已讀正文及本輪可見原始RAZ記錄。不得把RAZ候選提升為核准資產。
- 每項能力含標準對照、具體語言構件、現有素材或方法、可觀察成果。以下為本輪提出的21項可組合功能（非CEFR官方固定21項、非課程數、非舊V2 20節點替代版）；SOURCE=已有直接相關語言來源或明確方法候選，仍須驗證教材准入與實際教學效果；PARTIAL=有來源方向但缺重要實際材料/任務證據。級別為候選入口/發展範圍，並非全功能等級判定，特別標記一般CEFR描述與EGP具體用法的差別。

### 候選功能矩陣（21項）
| ID | 可觀察能力 | 級別候選 | 官方對照 | 既有來源／構件 | 驗收操作（設計候選，未試教） | 素材證據 |
|---|---|---|---|---|---|---|
| R01 | 理解簡短指令 | Pre-A1→A1 | S；C48 | EVP列5263/5264；實際指令語料待補 | 聽指令後選物或做動作；不靠跟讀 | PARTIAL |
| R02 | 理解熟悉的提問 | Pre-A1→A1 | S；C48/72 | EVP10786/11244/11294/11302；Pattern360 E001 C；SPK-07 | 不展示文字，回答所問資訊 | SOURCE |
| R03 | 辨識時間、地點及具體資訊 | Pre-A1→A1 | C48；M | EGP82/938/940/803；Pattern360 E001；KET聽力L1行193–204 | 聽短訊息，選出正確地點或時間 | SOURCE |
| R04 | 閱讀常見詞、標示與簡短資訊 | Pre-A1→A1 | S；M | EVP233/6698；R1-01/02/03；標示原件待補 | 看新文字指出用途或關鍵資訊 | PARTIAL |
| R05 | 理解簡短故事與人物指涉 | Pre-A1→A1 | S；M | RAZ A 7/11/12 逐頁候選；R3-04/05；EGP1024/1030；完整敘事樣本待補 | 以圖文或閱讀材料指出人物、事件及順序 | PARTIAL |
| P06 | 命名熟悉人物、物件 | Pre-A1→A1 | S；C62 | EGP778/311；EVP233/1866/6776；RAZ A11候選1–4 | 換物件後獨立說出名稱 | SOURCE |
| P07 | 介紹自己、家人及所有物 | Pre-A1→A1 | C62；S | EGP346/751/1030/1186；EVP5091；RAZ A11候選1–8 | 說出自己的真實資訊；不要求公開地址 | SOURCE |
| P08 | 描述外觀、性質、位置及狀態 | Pre-A1→A1 | S；M；C62 | EGP44/48/938/940/1186/1216；RAZ A12候選1–7；Pattern360 E001 A/B | 改變對象或位置，給出符合情境的描述 | SOURCE |
| P09 | 描述能力與可能性 | A1候選（固定chunk可提前） | M；C62（一般描述） | EGP488/490/493/497/724；EVP10858/10879；RAZ A7候選1–8 | 換動作後表達能/不能；區別能力與可能性 | SOURCE |
| P10 | 描述動作、習慣及日常活動 | A1→A2 | M；F；C62 | EGP87/128/956/970/971/1188；Spoken360 U05-NEB-E001–002；動作進行/習慣對比樣本待補 | 說現在正在做什麼或平日做什麼，依情境區分 | PARTIAL |
| P11 | 表達喜好、願望及需求 | A1→A2 | C72（即時需求）；F（活動） | EGP84/672/1196/1197；EVP5352/9981；SAFE_CHUNK_002197/003345（重複來源模板） | 表達真實選擇或需求，不只重述示範 | SOURCE |
| P12 | 連接資訊、描述簡短事件或故事 | A1圖像支援→A2終點 | M；F；C62 | EGP173/241/286/887/889；EVP7/8/12/13/9665；SPK-11/12/13、KW-401/501；完整故事素材待補 | 依圖說事件，再換圖驗證連貫；不固定句數 | PARTIAL |
| P13 | 拼寫、抄寫及自主寫簡單句 | Pre-A1→A1 | S；M | EGP777/787/179；EVP10346；實際紙筆/識字資料待補 | 區分照抄、聽寫、自主寫句，保存文字原答 | PARTIAL |
| P14 | 寫簡單訊息、描述與故事 | A1短句→A2終點 | M；F | KW-101/103/105/201/203/401/501；EGP173/286/1024；實際完整訊息素材待補 | 依讀者目的交付必要資訊；A2不啟用 | PARTIAL |
| I15 | 問候、道謝及社交回應 | Pre-A1→A1候選 | C72（固定表達/熟悉互動） | EVP10968/9318/11119；SAFE_CHUNK_000147/000161/001454/002924 | 在適切時機主動或自然回應；不只朗讀 | SOURCE |
| I16 | 回答問題及提供相關資訊 | Pre-A1→A1 | S；C72 | Pattern360 E001 C/D；SPK-09/10/11 | 自然短答可完成溝通；完整句訓練另外記錄 | SOURCE |
| I17 | 主動提出問題、獲得未知資訊 | Pre-A1個人固定問答→A1 | C72；M | EGP206/489/1023/1027/1133；Pattern360 E001 C/D；RAZ A12候選8；Spoken360 0問號缺口 | 有真實資訊差，學生自行提問，不由老師代問 | SOURCE |
| I18 | 請求、提供協助與物件交換 | A1候選→A2常規交換 | C72（即時需求）；EGP具體功能 | EGP491/496/672；EVP10827/10828/3817；SAFE_CHUNK_000776/002197 | 透過語言完成請求或提供協助；非文法填空 | SOURCE |
| I19 | 表示沒懂、要求重複及澄清 | A1表示不理解；A2簡單要求重複/澄清（可提前教固定chunk） | C89（文字抽取核對，該頁截圖本輪未取成功） | SPK-08；EVP9318；SAFE_CHUNK_000776；初階澄清原句待補 | 遇聽不懂時主動發出修復訊號；確認老師重述後的理解 | PARTIAL |
| I20 | 確認、選擇、同意及輪流 | A1簡單同意/不同意→A2短交換 | M；C72；F | Pattern360 E001 D/G；EGP285/291；SPK-24/25/26 | 針對對方資訊回應並有機會交棒；非背稿 | SOURCE |
| M21 | 轉達具體資訊 | Pre-A1/A1簡單資訊→A2短訊息 | C93（文字抽取核對，該頁截圖本輪未取成功） | R1-03、SPK-13為間接支援；原始轉達任務未取得 | 聽/讀一則資訊後告知未看到來源者；區別直接回答 | PARTIAL |

實際計數：理解R=5、產出P=9（含書面）、互動I=6、轉達M=1，合計21；SOURCE=12、PARTIAL=9，21/21有標準對照及可追溯來源或部分證據，0/21真人驗收，0/21正式教材准入；不可將SOURCE比例當作完整CEFR覆蓋率。矩陣不是對109筆EGP/784筆EVP的逐項完整映射；未映射列保留，不推定可刪。原21 ID僅研究索引，非新增軟體schema或能力圖譜實作。

### 跨功能的語言支援與測量

- 音韻/語音辨識、可理解發音、詞義理解與提取、自然語塊、形態句法、指涉/連接與流暢度是多項活動共用支援；不能用一次完整句或跟讀判定掌握。Phonics、字母音、解碼、拼寫及真實音訊辨識缺充分原始教學/聲學證據，保留缺口。閱讀/寫作需文字/紙筆，不用Live口頭轉述冒充實際書寫證據；Live語音轉錄與原聲也不能等同。R03需區分「完成該語言行動所需構件」與「可在教學中提供的支援」，不要求先掌握全部文法。R04才正式研究方法及教師契約。
- 例一：RAZ_A_7_CAND_000001 原文My dog can jump. (p3,120–2350ms) 與EGP列493/EVP列10858支援P09。可以先用固定語塊表達能力，再驗換動作、換主詞、肯否定及I17提問；這些後續操作是候選，不代表原RAZ有全部問答、音訊已聽或真人已會。例二：RAZ A11 candidate1與5（p3、p7）提供單/複數的物件介紹素材，並非要先完成名詞複數單元；A12 candidate8 (p10)是疑問句，支援I17的提問來源，但閱讀問句不等於自主發問。例三：Pattern360 E001 C/D問答可以支援I16/I17，若老師直接給出問題及答案，只可作示範/支援證據；需有未告知資訊才測自主提問。
- 既有E1–E5/M1–M5證據觀念可保留，不另造評分系統。各能力區分接收、模仿、支援下完成、獨立完成、遷移及延後保留；允許CEFR本來承認的互動支援（重述/慢速/圖像），不得把其全部等同提示答案，也不以是否長句作唯一標準。學習者自己請求重述可成為I19證據；老師給答案仍屬直接支援。
- 不把KET考試固定字數、時限、模板硬套到Pre-A1/A1；不以360場景/201993句子/109文法列數量推定課堂數。舊教材保留可重用價值。本輪由目前GPT-6.2研究及確定性資料讀取，未獨立Astra、未Live試教。

### 本段交握

TASK_ID = ALS-R02
OBJECTIVE = 以官方能力描述及實際既有來源建立可組合語言功能候選清單
INPUTS_AND_VERSION = R01A/B原來源、CEFR Companion Volume 2020、Cambridge S/M/F官方頁、EGP/EVP實際列號、Chunks/KET/RAZ/Reader來源
ACTUAL_WORK = 官方四類活動核對、109筆A1 EGP實讀、選定EVP/Chunk及來源對照、21項功能與可觀察驗收操作
OUTPUTS = 本會議04節矩陣及21項候選ID；不新增平行文件或程式
ACCEPTANCE_EVIDENCE = 21/21標準與來源/部分證據對照、4活動類型5/9/6/1、SOURCE 12/PARTIAL 9；只屬有界研究
LIMITATIONS = 官方全部descriptor未逐項映射；EGP/EVP非全量功能映射；語音/Phonics/完整真實互動及部分閱讀寫作轉達素材缺口，C89/93截圖未成功（文字已讀）；未獨立Astra、未真人/Live試教
STATUS = ALS-R02_COMPLETE_SCOPED_CANDIDATE_FUNCTION_INVENTORY
KEEP_OR_CHANGE = V1與原V2/舊會議保持；21項只作研究候選，不是正式能力/課程准入，無新題庫、無新程式、無新Skills
REQUIRED_OPERATOR_ACTION = NONE
NEXT_RESUME_TASK = ALS-R03_PrerequisiteAndLearningProgression
NEXT_SCOPE = 以21項候選功能及已定位構件推導必要先備、可用chunk提前學習、可平行發展、不同學生入口及Pre-A1→A1→A1+橋接→A2終點範圍；提供有證據的順序/反例與可觀察轉階標準。優先初階互動、語言提取、語音及識字雙軌；不按舊Unit排列，不將21功能固定成21堂課，不增加資料庫schema；R04才研究教學方法，R05才分課。
MAINLINE_DISTANCE = 5（R03–R07尚未結案）
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE
