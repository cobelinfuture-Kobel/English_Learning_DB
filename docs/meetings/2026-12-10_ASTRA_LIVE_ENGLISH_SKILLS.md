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


## 05｜ALS-R03｜Prerequisite and Learning Progression

### 輸入與證據

前文件head 4f01a0b93b04ff160e845e0487627deb55080029，CI 48560947415 SUCCESS，PR749 OPEN unmerged。直接回讀第04節完整21項矩陣。原研究head bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE。保持R01統計、R02 12 SOURCE/9 PARTIAL，未取得新正文的缺口不自動關閉。無新程式、正式教材、課數或Skills。
- 重新讀取原EGP Data列44/48/173/206/286/311/346/489/491/493/496/724/938/940/956/970/971/1023/1027/1030/1133/1186/1188/1196/1197/1216（25筆，均A1，保留原id與Guideword/Can-do），如493=ABILITY、489=QUESTION、496=REQUESTS、724=CAN'T、206=BE INTERROGATIVE、346=POSSESSIVE DETERMINERS；這些是可使用的形式/功能，不是研究已證實的嚴格習得先後。回讀safe chunks 000147 good morning、000161 thank you、000776 Excuse me、001454 How are you?、002197/003345 would like sth/to do sth（同模板）、002924 see you；均A1。SAFE_CHUNK_000776本身僅表示Excuse me，不能當成完整要求重述的直接證據；I19仍PARTIAL。RAZ A7/A11/A12原候選使用R01B來源及本對話可見正文，未升格。
- S/M/F Cambridge官方能力頁重讀：https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/starters/ 、https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/movers/ 、https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/flyers/ 。Starters包括理解簡單指令/提問、命名、描述、短故事、拼寫抄寫與簡答；Movers包括簡單對話、簡短同意不同意、看圖故事、標示/短文字、簡單提問與書寫。CEFR官方descriptor search https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-descriptors-search 及口語質性量表 https://www.coe.int/en/web/common-european-framework-reference-languages/table-3-cefr-3.3-common-reference-levels-qualitative-aspects-of-spoken-language-use ：A1可短且主要為預組表達、依賴重述；A2仍可能停頓及犯基本錯誤，使用簡單連接詞；不將流暢度定為速度或無錯。這些標準提供能力目標而不直接規定課程順序。
- Boers & Lindstromberg (2012), Experimental and Intervention Studies on Formulaic Sequences in a Second Language，https://www.cambridge.org/core/journals/annual-review-of-applied-linguistics/article/abs/experimental-and-intervention-studies-on-formulaic-sequences-in-a-second-language/A2ACDF54604CFAC4443240748360C403 ，查閱公開研究索引/摘要；doi短鏈開頁未成功。支持研究語塊教學，非證明所有兒童固定走formula→pattern→creative的單一路徑。
- IES/WWC 2016 (2019 revised) Foundational Skills to Support Reading for Understanding K–3 https://ies.ed.gov/ncee/wwc/PracticeGuide/21 ，重讀建議2/3強證據（音素與字母連結、解碼/字詞）、4中等證據（連貫文本）；適用來源為K–3，不直接外推成台灣EFL課時。IES/WWC 2014 Teaching Academic Content and Literacy to English Learners https://ies.ed.gov/ncee/wwc/PracticeGuide/19 ，公開索引支持口語和文字整合。Kim & Webb (2022) spacing meta-analysis https://doi.org/10.1111/lang.12479 ，公開摘要支持分散練習與延後保留、效果依任務而異；未定固定複習天數。研究來源支持設計原則，沒有驗證本方案21項的習得順序。

### 學習路徑契約（候選）

必要先備只針對某個具體任務的獨立完成（如該詞義、指涉、語用目標、對應媒介的解碼或表達構件）；不作全課程的硬解鎖，不要求教學前全部具備，可在該課提供支援。Chunk提前入口允許理解並使用固定表達，不把固定句答對當成新語句生成、文法泛化。SUPPORTS為可共同發展的能力，不當硬先備；口語及識字平行而非等任一軌完結。R03選擇以功能行為與局部構件表示依賴，不另建圖譜/程式schema。

三條同步工作路徑（研究分組，非三個必修單元）：口語理解與產出(R01–03,P06–12)；互動與資訊轉達(I15–20,M21，M21跨媒介)；識字、閱讀、寫作(R04–05,P13–14，R05亦可聽故事)。R05和M21跨路徑，不能重複計為新功能。從第一階段即安排基本互動，口語不受完整phonics限制；自主閱讀需文字辨認/解碼與語言理解，自主寫作需實際文字證據。

### 21項功能的入口／必要構件／發展操作
| ID | 可開始的入口 | 獨立任務必要構件（局部而非全單元） | 下一步取證 | 發展範圍 |
|---|---|---|---|---|
| R01 | 熟悉動作指令＋實物/示範 | 辨認本次指令的動作與物件；若有位置要求還需辨認關係 | 撤除動作示範，改物件或指令；保留正常慢速 | Pre-A1→A1 |
| R02 | 熟悉個人或物件問題 | 辨認問句所求資訊，不必能自行造問句 | 換問法或指涉，回答/選擇相符資訊 | Pre-A1→A1 |
| R03 | 辨認名字、數量、位置或時間 | 理解當次資訊與對應概念（如時間表示） | 新短訊息中抽取所需資訊；不先提示答案 | Pre-A1→A1 |
| R04 | 熟悉印刷詞、圖文配對 | 文字辨認或解碼＋該詞義/文本關鍵資訊 | 新文字、撤除猜圖線索；標示/短訊息理解 | Pre-A1→A1 |
| R05 | 聽短故事或圖文共讀 | 聽故事需口語理解；獨立閱讀另需文字解碼；追蹤本次事件與指涉 | 不同短故事辨認角色、主要事件、順序；分開聽/讀 | Pre-A1→A1 |
| P06 | 實物命名或圖像命名 | 對象與詞義建立關聯；主動提取本次詞 | 換同類實例自主命名；不需先說完整句 | Pre-A1→A1 |
| P07 | 固定個人介紹、所有物語塊 | 理解所表達資訊與稱謂/所有關係；固定表達即可 | 替換人物/物件而保持意思，再觀察新組合 | Pre-A1→A1 |
| P08 | 單一物件或人物的簡單描述 | 掌握本次性質/位置詞義與可用表達；不需先掌握所有BE | 變換對象、性質、空間關係；觀察指涉和適切表達 | Pre-A1→A1 |
| P09 | I can…等固定語塊＋熟悉動作 | 辨認能力意義與動作；自由組合需modal+verb構件 | 換主詞與動作，依真實情境表達can/can't；再分能力/可能性 | A1；語塊可提前 |
| P10 | 常見日常活動及眼前動作表達 | 當次動作詞義與時間語意；若要區別習慣/進行需相應形式控制 | 同動作比較平日與當下；不以背誦定義代替運用 | A1→A2終點 |
| P11 | 熟悉喜好或需求語塊 | 理解選項/需求，能提取適切表達 | 真實換選項與需求，能自主表達並在適合時延伸 | A1；固定語塊可提前 |
| P12 | 圖像提示下兩個相關訊息或很短故事 | 理解事件關係，能提取相關語言；需連貫時才檢查指涉與連接 | 換事件/圖像，連接資訊並保持語意；不固定句數 | A1圖像支援→A2終點 |
| P13 | 字母音/詞形、抄寫或熟詞拼寫 | 自主寫詞需相應音形/正字法；寫句另需意義與組合 | 分開抄寫、聽寫、自主造句，實際留文字 | Pre-A1→A1 |
| P14 | 短訊息與簡單描述 | 本次讀者/目的/資訊要求＋可用寫詞/寫句能力 | 換讀者或情境，書寫完整所需資訊；敘事擴展另驗 | A1→A2終點 |
| I15 | 問候、道謝固定表達 | 辨認當下社交情境及表達意義 | 換對話者/時機能適切發起或回應 | Pre-A1→A1 |
| I16 | 自然短答或簡短完整句 | 理解本次問題與相關資訊；完整句只在形式目標時要求 | 新問題自然回答，明確區別溝通/形式證據 | Pre-A1→A1 |
| I17 | 固定個人問句、熟悉資訊缺口 | 知道自己想知道什麼及可用問句；不需先會所有問句倒裝 | 老師持有未告知資訊，學生自行提出相關問題；換資訊缺口 | Pre-A1固定→A1 |
| I18 | 請求/提供物件或協助的固定語塊 | 能辨認需求與對方角色，適切提出請求/提供協助 | 換物件/需求，達成實際交換；擴展句型另驗 | A1；語塊可提前→A2終點 |
| I19 | 簡單表示不懂、固定求重述用語 | 察覺理解困難；能發出可辨識修復訊號 | 真正未知資訊時主動澄清，重述後確認理解 | A1不理解→A2澄清終點 |
| I20 | 熟悉選擇、同意、不同意與簡短接話 | 理解對方上一輪資訊及當次選項/立場 | 角色互換、不同意見，觀察接話與交棒；不要求長對談 | A1→A2終點 |
| M21 | 聽/讀熟悉簡單資訊後告訴另一人 | 理解來源＋能用口語或文字重述必要資訊；兩者按媒介分開 | 未接觸原訊息的接收者能取得所需資訊；不等同直接答題 | Pre-A1/A1→A2終點 |

以第04節21個ID集合實際比對，21/21唯一對應、0缺列、0新ID、所有入口/構件/取證/發展範圍有值。這是文件完整性檢查，不等於習得順序經實驗證實。所有行仍為候選，R02素材證據分類不變。

### 四個發展範圍及升階證據

Pre-A1入口：熟悉詞與固定表達、簡短指令、個人問答、命名/簡單描述、圖像支持短故事及基礎拼寫抄寫。可正常使用圖像、慢速、重述；示範答案後跟說要記錄支援，不是自主表達。
A1：在熟悉不同實例中理解、主動提問與作答、描述及簡短寫句/讀短文本；以當次目標觀察意思、形式及互動，不要求每次長句或無錯。語言組合可逐步拓展到單/複數、指涉、位置、肯否定、簡單連接。
A1+（專案內橋接標記，不是本研究新增官方級別）：已有多個A1功能的穩定證據後，提高同一功能的變化度（詞彙/情境/對話者）、自主組合、相關資訊連接、主動提問/修復、延後保持；使用不同情境與課次取證，保留各能力差異，不以單一總分或固定百分比全域升級。允許在A1尚有局部缺口時進行較強能力的橋接活動。正式級別需獨立四技能評量。
A2終點對照：常規資訊交換、簡單連貫表達、較完整敘事及訊息；現階段只用於方向及覆蓋檢視，A2_UNLOCKED=false，不要求先達A2才教日常互動。

沿用原M1–M5（理解/辨識、支援、獨立、遷移、延後保留），M5為時間維度不是必須先通過的線性題序。記錄當次任務、初答/行為、語言構件、媒介、支援種類、是否已曝光、獨立新任務與延後證據；正常慢速/重述是標準允許的互動條件，不等於老師提供答案；若判斷聲學/辨音，不能只依語音轉錄。未知/未觀察不等於不會。一次正確僅支持該任務，跨情境/跨次穩定才建議提升挑戰。複習間隔與題量留R04/R05，無人為掌握百分比。

### 反例與不同學習者入口（紙面決策驗證，非真人測試）

1. 不會解釋BE疑問句但適切使用How are you?（SAFE_CHUNK_001454；EGP206/1023）。I15/I17固定語塊可開始，語法新問句待驗；不可要求重學全部BE。
2. RAZ A7的can能力固定形式可先理解及使用；換主詞/動作、can/can't或詢問能力需各自證據（EGP493/724/489）。不能因學生背會My dog can…推定can多功能、所有問句已掌握。RAZ A11 candidate1/5單複數介紹同理，不需先完成整個冠詞/複數單元。
3. 能口頭說但不認字：先持續P07/P08/I16/I17等合適口語；平行補R04/P13的音形/解碼。反向能朗讀但不能解釋，不判R05理解已會；保留口語和閱讀證據區別。
4. 文法填空正確但自然對話只答單字：先比較R02理解與I16相關短答是否成立，再觀察P06詞彙提取及P07/P08自主組句；必要時選語塊替換及撤除示範，後續I17資訊差提問。不可直接判BE不會或退回Unit01。自然短答在MEANING任務可成功，在FORM目標則另記句型尚未證明。
5. 能說兩句描述但從不主動提問：P12可繼續發展，I17以未知資訊、I19以真實溝通困難另測；不能用句數代替互動。Spoken360零問號結果僅證據缺口，非學習者能力測試。

候選入口四型：初接觸英文→R01/R02/P06/I15/I16及平行識字；閱讀較強而口語弱→口語提取、P07/P08/I16/I17，不重學已會識字；口語較強而閱讀弱→保持口語＋R04/P13；可自主組句但互動/連貫不足→I17/I19/I20/P12/M21，文字另驗。均先用少量當次證據定位；不預設特定學生程度。以上五反例均有可開始路徑且無全單元硬阻斷，為研究者紙面推演，非獨立模型或學生實驗。

### 本段交握

TASK_ID = ALS-R03
OBJECTIVE = 將R02功能清單變成可從不同入口同步發展的教學路徑，不重回V1文法單元
INPUTS_AND_VERSION = 第04節完整矩陣、原EGP 25列、7 safe chunk IDs、R01B及既有RAZ來源、CEFR/Cambridge與教學研究公開頁
ACTUAL_WORK = 逐項推導21功能入口與任務必要構件/下一步取證；四範圍、三同步路徑、四學生入口、五反例紙面檢視
OUTPUTS = 本會議05節；原21項逐項發展矩陣與升階/證據契約
ACCEPTANCE_EVIDENCE = 實際集合對照21/21、0新增ID、0缺列；五反例無全單元阻斷（紙面設計檢視）
LIMITATIONS = 無獨立Astra、Live、真人學習試驗；非已證明習得序列；缺音訊/phonics/完整閱讀寫作/互動來源沿用R02；資料及研究僅有界查閱，未全篇系統性研究。A1+橋接、三路徑、四入口為本輪設計候選，待核准/試教，不是官方固定分級
STATUS = ALS-R03_COMPLETE_SCOPED_CANDIDATE_PROGRESSION
KEEP_OR_CHANGE = V1/原V2/舊會議KEEP、原21功能與12 SOURCE/9 PARTIAL保持；不新增圖譜/程式/題庫/正式Skills
REQUIRED_OPERATOR_ACTION = NONE
NEXT_RESUME_TASK = ALS-R04_TeacherCoreAndTeachingMethodResearch
NEXT_SCOPE = 直接把已定候選路徑轉成可交給GPT-Live的教師教學方法：有效口語輪流、等待、理解/提取/組句、精準回饋、支援撤除、自然短答與形式練習、語音與文字分工、課後紀錄及延後複習；用研究與KET既有教師方法定位支持，不再盤點或重建能力；先定Teacher Core及少量可重用方法的候選契約，R05才分課，R06才封裝試教。
MAINLINE_DISTANCE = 4（R04–R07尚未結案）
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE


## 06｜ALS-R04｜Teacher Core and Teaching Method Research

### 範圍、來源與研究限制

使用者「下一輪」。前文件head d8d173492695ceddf06f70d3bee099d375059ba5，CI 48563044839 SUCCESS，PR749 OPEN unmerged；原V2 research bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE。已回讀第05節全部21項功能、三條同步路徑、M1–M5及入口契約。保留R02 12 SOURCE/9 PARTIAL與所有缺口。不改V1/原V2/舊69節會議，不建新引擎、不新增正式題庫/能力ID/正式Skills。研究由本對話GPT-6.2進行，非獨立Astra。以下公開研究查閱以摘要、官方公開建議及可讀網頁為限，不冒稱整篇系統性評閱。

研究對照：
- Nation (2007), The Four Strands, https://doi.org/10.2167/illt039.0 ：有意義理解、產出、聚焦語言知識、流暢度四軌；全課程大致均衡，不強制每堂各25%，不把跟讀當全部流暢度。
- Lyster & Saito (2010), Oral Feedback in Classroom SLA: A Meta-Analysis, https://www.cambridge.org/core/journals/studies-in-second-language-acquisition/article/abs/oral-feedback-in-classroom-sla/4999EE1C8379B2BF026B148EAF373CA1 ：15課堂研究、827學習者，口語修正有益，prompts整體效果大於recasts；非證明所有兒童/每種錯誤都用prompt最優。
- van de Pol, Volman & Beishuizen (2010), https://doi.org/10.1007/s10648-010-9127-6 ：鷹架需依實際反應、逐步撤除及責任轉移；不只提供提示。研究亦指出量測困難。
- Boers & Lindstromberg (2012), https://doi.org/ggr4fg ：語塊介入研究回顧；支持研究多詞表達，非固定習得階段的證明。
- Mackey (1999), https://www.cambridge.org/core/journals/studies-in-second-language-acquisition/article/abs/input-interaction-and-second-language-development/D09BD3D63DC401DC57FC3ABB4B332588 ：ESL互動與問句發展研究；支持安排有目的互動，不能直接外推AI兒童課效果。
- Kim & Webb (2022), https://doi.org/10.1111/lang.12479 ：公開摘要顯示分散練習有中至大效果，較長間隔在延後測驗更有利，等距/漸增差異不顯著；全文開啟失敗，未定統一間隔。
- IES/WWC (2014) https://ies.ed.gov/ncee/wwc/PracticeGuide/19 ：官方頁建議1/2強證據（跨日多樣詞彙活動、口語書面整合），建議3規律結構化寫作機會為minimal evidence；不誇大證據等級或直接移植美國K–8學科課。
- Ingram & Elliott (2016), https://doi.org/10.1080/0305764X.2015.1009365 ，教師等待時間與互動行為分析；用作等待及避免過早接話設計參考，不聲稱特定秒數對Live最有效。
- KET既有報告實際重新定位：KET口語SRT知識化試驗報告.md（file_00000000e9b071fda9aef6a4f231409c）SPK-07/08/09/10/11/12/13/19/20及第6節錯誤圖譜SPK-24/25/26；SPK-11 P01 12:52–15:30等為報告的時間碼，未重聽原音。KET聽力SRT知識化試驗報告.md（file_00000000585871f890906b5bd148da0d）結論及十家族方向，原報告PASS_WITH_GAPS；KET寫作SRT知識化試驗報告.md（file_00000000fb847230855ba0174fb36c1e）KW-101/103/105/201/203及第10節練習家族。閱讀報告本輪搜尋未重新命中，沿用R01B/R02已讀定位，不稱再次驗證。上述為衍生教師研究，不是本輪重新審完全部原始SRT。KET固定考試字數、時間、必答長句及模板不移作Pre-A1/A1硬規則。

### Teacher Core 共用契約（候選指令，R06才封裝並試教）

TC1 課前：只使用當課包核准目標、程度、素材與學習紀錄；每堂候選1–2個主要功能（不是科學固定值），可搭配舊能力複習。確認媒介及已知詞彙，不依Unit序號；未知先診斷。素材缺失時不冒稱已讀或發明來源ID。A2僅對照。
TC2 互動：英文為主要教學語言，短而清楚、符合程度、自然語速可調慢；必要時簡短中文解義再回英文。不設任意英語使用百分比。每次提出一個主要問題或動作，結束發言讓學生接話，未說完不故意打斷；不要連續自問自答、搶答或過度稱讚。若平台自動切斷，承認並讓學生繼續，記技術事件。等待不保證秒數或VAD設定；實際語音輪流在R06驗收。
TC3 目標模式：MEANING看訊息是否適切，接受自然短答；FORM明示目標（如完整句/BE選擇）再引導形式；INTERACTION看學生是否發起、回應、修復、接話與達成溝通；三者可在同課切換但需清楚標明，不把語量、文法、口音或速度當唯一成功指標。
TC4 理解先取證：先問或呈現任務，保留初答。若沉默/答非所問/語音不清，先確認有無聽懂、詞義與題意；不是直接判文法錯。先重述、簡化、使用已知詞或視覺支援。若無法看見物件/書寫或聽辨不可靠，要求家長確認或標未觀察。
TC5 回饋：先確認成功傳達的意思；錯誤妨礙理解則優先澄清；目標形式錯誤先給最低有效提示（自修→局部提示→部分句→必要時完整示範，可跳階），等學生回應；非目標且不妨礙理解的錯誤可稍後處理。若模型不確定先澄清，不把可接受變體當錯。示範後重述屬支援，不是獨立。提示失敗則降低負荷或暫停另教，不無限追問。
TC6 自主與互動：依目標安排換物件/動作/對話者、無答案提示的新任務、資訊差/角色互換；老師保留未告知資訊讓學生發問，學生能要求重述即適切回應。不要在評量時先把答案說出。若素材已曝光則明示複習或未知，不冒稱陌生。
TC7 媒介：聽力不能用讀字幕代替，閱讀不能用聽懂代替，寫作需可查看文字。發音以可理解性為目標，ASR轉錄不是聲學證據；語音不清先澄清，無可靠原聲/視覺或時間記錄時標未驗。不要求提供敏感個資；學生要求停止、疲倦或不適即調整或結束。
TC8 課末與交握：用實際可取得的原答/行為、支援與新情境證據記錄M1–M5；同堂新題與延後保持分開。只記代表性實際原答，無原始紀錄時寫教師回憶/未記錄，不生成逐字稿。課前回顧→有意義輸入→自主使用→按需形式回饋→獨立再取證為可重用循環，不要求每堂全套；流暢度使用已熟悉材料，跨課回顧與延後取證。課後建議具體下一個能力/素材/支援，不自動宣布掌握、升級或更新正式課綱。

### 六個可重用 Teaching Method 候選（不是6堂課）
| ID | 方法 | 直接適用功能 | 教學操作 | 來源 | 取證 |
|---|---|---|---|---|---|
| TM01 | Comprehensible input / 聽懂與取義 | R01 R02 R03 R05 | 熟悉詞義、慢速短句/實物；先讓學生選物、完成動作、回答資訊，再依困難重述；不將跟讀當理解 | Nation四軌；KET聽力報告的預測/定位/檢查、SPK-07 | 未展示答案的理解反應；若看不到實物由家長核實，否則未觀察 |
| TM02 | Vocabulary, chunks and form / 詞彙語塊及形式 | P06 P07 P08 P09 P10 P11 | 建立聲音/詞形/意思聯結→提取→有意義替換→必要時局部文法對比；一次聚焦一個主要構件，其他錯誤不打斷理解 | Boers & Lindstromberg；IES建議1/2；R01A Chunks、EGP/EVP、RAZ A7/A11/A12 | 新實例自主提取；固定語塊使用與自由組合分開記錄 |
| TM03 | Guided production / 自主組句與連續表達 | P07 P08 P09 P10 P11 P12 I16 | 先收原答→必要時句首/局部提示→撤除→不同情境產出；按課程目標要求完整句或增加一項相關資訊，不固定長度 | van de Pol；KET SPK-09/10/11/13；Nation output | 原答、支援後回答、無答案提示的新回答；語意與形式分開 |
| TM04 | Purposeful interaction / 真實互動與轉達 | I15 I16 I17 I18 I19 I20 M21 | 角色互換、真實資訊差、請求及澄清；教師不代學生發問；對未理解先修復，依回答追問，明確交棒；轉達需另一未取得原資訊的接收者或有界角色模擬 | Mackey；KET SPK-08/09/24–26（24–26本輪重讀錯誤圖譜）；CEFR R02/R03 | 學生主動提問、請求、接話或澄清及達成溝通；模擬接收者不得冒稱真人 |
| TM05 | Literacy and discourse / 識字閱讀與寫作 | R04 R05 P13 P14 M21 | 分口語理解、音形/解碼、文本理解及文字產出；先辨意思/讀者→提取資訊→實際文字→針對內容及形式回饋；Phonics依現有合格材料，不擅造讀音評分 | IES/WWC 2014建議2/3及R03 K–3指南；KET KW-101/103/105/201/203；R02 RAZ來源 | 閱讀原文理解及可查看書寫；未提供文字或音訊不聲稱已驗 |
| TM06 | Fluency and spaced retrieval / 流暢度與分散提取 | ALL | 已熟悉語言用變化情境、短對話及跨課重用；先嘗試提取再回饋，間隔依表現調整，不以速度/長度或無錯唯一計分 | Nation fluency；Kim & Webb 2022 | 當次獨立及跨情境證據、延後再測日期與是否提示；不把同堂反覆跟讀算保持 |
方法重疊是有意設計，不是能力新增。TM06橫跨所有能力；實際用JS將TM01–05直接映射ID聯集與第05節21項ID集合比較，21/21、0缺項、0額外功能，非教學效益測試。Teacher Core統一掌管回饋及支援，不再為每種錯誤另造Skill。R05依課程目的組合適合方法，R06再決定實際封裝粒度。

### 教學決策桌面走查（10個候選反例；人工式推演，非獨立模型/Live/真人）

| 案例 | 學生情境（假設） | 目標 | 建議Live下一步 | 證據界線 |
|---|---|---|---|---|
| C01 | 問 Where is your bag? 學生 In my room. | I16 MEANING | 接受相關短答，依內容接話；不強迫重答完整句 | 溝通成功；FORM未取證 |
| C02 | 同一短答，但本次目標P08完整位置句 | P08 FORM | 說意思對了，請用完整句；需要時只給 My bag…，等學生答；換物件再測 | 初答形式不足；提示及新題分記 |
| C03 | The book are on the desk.（位置正確） | P08 FORM | 先聚焦單數BE，提示 is or are?；等待自修；必要時示範；換主詞再測 | 位置意思正確；BE待確認；提示後不算獨立 |
| C04 | 沉默或答非所問 | R02/I16 | 不連續追問或直接給答案，先短重述，再用熟詞/選擇辨認理解，若仍無法繼續降低難度或換活動 | 原因未確定；非零分或判不會 |
| C05 | 學生說 Can you say that again? | I19 | 適切重述，不先糾正表達；再取得理解反應 | 修復行為與聽力理解分別記錄；不判A2已達 |
| C06 | 學生準確跟讀 I can swim. | P09 | 承認跟讀，換熟悉動作/主詞讓其自主產出，若需提示則記錄 | 模仿不是自由組句或遷移 |
| C07 | 語音轉錄顯示 ship/sheep 不確定 | R02/語音 | 先澄清所指詞，必要時請重說；不據轉錄判發音或聲學錯誤，若無可靠證據標待核 | 語音評量未確定 |
| C08 | 口頭說了正確訊息，未交書寫 | P14 | 認可口語組織，要求實際寫出並提供文字；無文字則未測寫作 | 不能用口述證明書寫 |
| C09 | 老師自己問完又自己回答 | I17 | 保留隱藏資訊，給學生主動發問機會，必要時提供問句鷹架；另換資訊差測自主提問 | 教師代問/完整示範不是學生自主提問 |
| C10 | 新情境答錯或孩子疲倦要求停止 | M4/全部 | 記錄新錯誤及支援；必要時縮小任務，安排後續複習，不無限重問；尊重停止 | 未穩定/未測分開；不偽造完成或保留 |
以上為研究者對TC1–8的反例走查，不是10條實際語音或程式測試，不計通過率；需R06真人觀察教師是否實際做到。

### 課後交握最小格式（未試教空白模板）

課次/日期、課程ID/版本、主要與複習功能、實際媒介/素材來源、學生原答或可核實行為、目標模式、意思與形式/互動分項觀察、教師實際支援（正常重述/局部提示/示範等）、支援後回答、獨立新任務與曝光狀態、M1–M5各自證據/未觀察、語音/平台/紀錄不確定性、下一課建議及待延後再測日期（建議而非已安排）。不將教師回憶冒充錄音逐字紀錄。課程設計先保留簡潔可手動交握，不建立新資料庫或自動排程。若無真實答句，不預填學生能力分數。

### 本段交握

TASK_ID = ALS-R04
OBJECTIVE = 可直接作為未來Live教師共用指令的教學方法研究
INPUTS_AND_VERSION = 第04–05節、8項公開研究/官方指南來源、3份KET報告重讀定位、R01B原有語料來源
ACTUAL_WORK = 研究對照、8項Teacher Core候選契約、6個方法候選、21功能直接映射集合檢查、10個教學決策桌面反例、最小課後交握欄位
OUTPUTS = 本會議06節，Teacher Core與Method指令候選；R06才封裝
ACCEPTANCE_EVIDENCE = 21/21功能覆蓋（TM01–05聯集）、0缺ID、0新增能力；10情境人工推演，無真人/模型測試率
LIMITATIONS = 研究多為非AI課堂，不能外推GPT-Live效果；部分只讀摘要，未重讀閱讀報告/原音訊；語音等待、載入指令、資料記錄實機未驗；R02素材缺口保留。8規則/6方法及候選1–2主功能為本輪設計，非官方教法或正式課程數；無獨立Astra、無真人試教
STATUS = ALS-R04_COMPLETE_SCOPED_CANDIDATE_TEACHER_CONTRACT
KEEP_OR_CHANGE = V1/原V2/原會議KEEP；不新增正式Skill、正式題庫或程式，不提前鎖課數
REQUIRED_OPERATOR_ACTION = NONE
NEXT_RESUME_TASK = ALS-R05_CourseCurriculumDerivation
NEXT_SCOPE = 直接使用21功能/發展路徑/Teacher Core/6方法與來源證據推導Pre-A1、A1、A1+橋接候選課綱；每課有主目標、局部先備、語言構件與素材引用、教學方法、任務與M1–M5取證/複習安排；驗證21功能覆蓋及來源缺口、語言知識涵蓋，依實際能力組合決定合理課數；優先可試教的第一課，避免一次生成大量固定教材。不把A2終點啟用。R06才正式封裝並檢查Live實機相容性。
MAINLINE_DISTANCE = 3（R05–R07尚未結案）
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE


## 07｜ALS-R05｜Course Curriculum Derivation｜候選課綱 V0.1

### 範圍與來源

使用者「下一輪」。前文件head fe74c13d3983d3575780594c7005cb3de4b18637，CI 48565186419 SUCCESS；PR749 OPEN unmerged；研究head bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE。直接回讀本會議04–06節全部21功能、局部先備、8項Teacher Core、6方法及交握契約。原R01A/B來源、CEFR/Cambridge對照、R04研究依據與12 SOURCE/9 PARTIAL不變。本輪不新增外部來源或重複大規模盤點。重新直接讀取掛載原EGP Data工作表所有A1 Guideword/Can-do，共109列；讀取原safe chunks檔，核對000147 good morning、000161 thank you、001454 How are you?、002924 see you、002197 would like sth/to do sth均A1。R01–04已記錄的其他來源引用為繼承之定位，非本輪逐篇再驗。選材尚須核准與實機取得。RAZ候選不升格、Pattern360 staging不直接當正式runtime。舊Unit只作資源來源。

### 課程設計決策

17課程群（Pre-A1 6、A1 7、A1+ 4）為本輪設計候選，非官方規定、非實驗證明的最少課數、非17堂固定時長。每群最多2個主要功能，共34主要功能配置次數、聯集21項；可在多課重用，方法/複習/次要構件非新能力。Pre-A1基本理解與互動、識字可並行；A1生活任務按局部先備與學習證據選擇；A1+提高已學功能變化度/連貫/修復與遷移，不解鎖A2。Course ID不是解鎖順序：PA05可與PA01–04同時開始，PA04可在PA03前，PA06可在會話初期採圖文聽讀；A01/A02/A03/A04無全群硬先備，A05可從最初用固定修復表達，A06需文字證據；A07及B01–04按具體任務先備，不要求通過全部其他群。每群可拆多次教學；課前依上一堂取證決定當堂1–2主功能、熟悉構件及所需新語言；不設定完成課數、固定總分鐘數或一律答對率。

| ID | 發展範圍 | 課程群 | 主要功能 | 局部先備 | 方法 | 既有來源候選 | 教學內容／任務 | 驗收及跨課複習 | 素材狀態 |
|---|---|---|---|---|---|---|---|---|---|
| PA01 | Pre-A1 | Let's Talk | I15 I16 | 熟悉社交情境、能聽辨本次問候或問題 | TM01/02/03/04/06 | SAFE_CHUNK_000147/000161/001454/002924；EGP81/1023；SPK-09–11 | 問候、回答近況、道謝、告別；較後擴展See you soon、電話自我識別；先收原答再視需要示範 | 換時機與問法，獨立回應或主動問候；下次回顧 | PILOT_CANDIDATE |
| PA02 | Pre-A1 | Listen and Do | R01 P06 | 實物可用，辨認當次動作/物件詞 | TM01/02/06 | EVP5263/5264/233/1866/6776；RAZ A11候選1–8（不升格） | 聽指令找物/動作，辨認及命名單數複數、數量、this；家長確認實際動作 | 換物件/動作，撤除示範；下次重用熟詞 | SOURCE_GAP_INSTRUCTION |
| PA03 | Pre-A1 | About Me | P07 P08 | 理解稱謂、人物/物件及性質，不需先懂全BE | TM02/03/04/06 | RAZ A11/A12逐頁候選；EGP346/1030/1186；既有描述來源 | 用my/your及熟悉人稱介紹自己/虛構家人、物品、外觀；逐課加入冠詞+形容詞、名詞片語、BE肯否定；可用my best friend固定語塊 | 換人物或物件，自主表達；後續A02以情境辨認位置 | SOURCE_REVIEW_REQUIRED |
| PA04 | Pre-A1 | Ask and Find Out | R02 I17 | 理解當次問題意義；有可問的未知資訊 | TM01/03/04/06 | SAFE_CHUNK_001454；Pattern360 E001 C/D（staging）；EGP206/1023；SPK-07/09 | 熟悉What/Where等問句及固定個人問答；教this/here/there等參照概念；先理解再由學生提問 | 角色互換，問未告知資訊；下一課再問不同資料 | SOURCE_REVIEW_REQUIRED |
| PA05 | Pre-A1 | Sounds and Words | R04 P13 | 按實際音韻/識字程度；可使用紙筆及文字 | TM05/02/06 | EVP233/6698/10346；EGP777/752/781；IES K–3；完整Phonics與文字材料待取得 | 字母音/音形配對、熟詞解碼、拼寫及抄寫；常見複合詞、專有名詞大寫；不以語音轉錄判拼寫 | 分開陌生可解碼詞、熟詞聽寫及書寫原件；課後同類新詞 | SOURCE_GAP_LITERACY |
| PA06 | Pre-A1 | My First Stories | R05 P12 | 理解當次人物/事件詞；可看圖，不需獨立閱讀 | TM01/03/05/06 | RAZ A7/11/12候選；EGP3/1024；SPK-11/13；完整敘事待補 | 圖文或聽故事，指出人物、物件與事件；短句描述相關資訊、it指涉及簡單連接；不能把三本重複句型讀物當完整故事覆蓋 | 換圖/短故事，辨認角色/事件；區分聽懂及閱讀理解 | SOURCE_GAP_STORY |
| A01 | A1 | Things I Can Do | P09 I17 | 理解能力意義及熟悉動作；可從I can…開始 | TM02/03/04/06 | RAZ_A_7_CAND_000001（p3，120–2350ms，候選）；EGP488/489/490/493/497/724；EVP10858/10879 | 用can/can't說能力；換主詞與動作，詢問他人；另在適切情境區分可能性，不把can各義項合併 | 自主問答及新動作表達；延後換人物 | SOURCE_REVIEW_REQUIRED |
| A02 | A1 | Where and What | P08 R03 | 懂當次物件、性質或位置概念 | TM01/02/03/04/06 | U01-SENT-1C29ABFD5F33C42D（歷史ADMITTED）；Pattern360 E001 A/B/C（staging）；EGP938/940 | 描述位置/性質、there is/are、here/there、very+形容詞，結合數量；使用實物改變位置，區分in/on等詞義 | 不見示範答案，依新場景描述與理解；下一次找不同物件 | SOURCE_REVIEW_REQUIRED |
| A03 | A1 | Likes and Needs | P11 I18 | 理解實際選項、需求及交談角色 | TM02/03/04/06 | SAFE_CHUNK_000776/002197/003345（末二同模板）；EGP491/496/672/1196/1197；EVP5352/9981 | 選擇食物/活動，說喜好與願望、really/very much、like to/-ing、would like；can請求/提供協助，everything作賓語適切擴展；固定語塊不等於自由文法 | 用真實選擇/新物件完成請求；另換需求再測 | SOURCE_REVIEW_REQUIRED |
| A04 | A1 | My Daily Life | P10 R03 | 熟悉當次動作、日常時間及頻率語意 | TM01/02/03/04/06 | Spoken360 U05-NEB-E001–002歷史卡；EGP87/128/953/956/969–971；KET聽力L1行193–204 | 描述日常活動與當下動作；現簡/現進、頻率副詞、時間片語、否定、常用動詞及介詞搭配；對比素材需核准 | 相同動作不同時間語境；聽取時間資訊；下次回顧 | SOURCE_GAP_ASPECT |
| A05 | A1 | Let's Work It Out | I19 I20 | 有基本溝通意圖；不要求完整文法或句長 | TM01/03/04/06 | SPK-08/24–26；Pattern360 E001 D/G；EGP285/287/289/291；SAFE_CHUNK_000776僅Excuse me非求重述 | 表示不理解、固定重述請求可提前、確認/同意/不同意/選擇及輪流；and/or列表、but對比；保留資訊差 | 學生在真正不懂或選擇時主動修復/接話；不要誘導背稿 | SOURCE_GAP_REPAIR |
| A06 | A1 | Messages and Invitations | R04 P14 | 能辨認必要文字、讀者與目的；有實際書寫媒介 | TM01/03/05/06 | KW-101/103/105/201/203；EGP328/436/437/657/661/670；R1-01/02/03歷史定位 | 讀標示/短訊息、寫一句或數句必要資訊；簡單邀請與will計畫、this+未來時間、would like to invite；先短訊息不套KET字數 | 換讀者或邀請情境，保留文字原件；後續B04再寫 | SOURCE_GAP_TEXT |
| A07 | A1 | Listen, Read and Tell | R05 M21 | 理解來源的具體訊息；能用適切媒介轉達 | TM01/03/04/05/06 | R1-03、R3-04/05、SPK-13間接方法；EGP1025/1028/802；RAZ候選 | 聽或讀短訊息/圖文，指出人物與事件；轉達給未讀來源者，練賓格與指涉；模擬接收者明示 | 接收者可取得必要資訊；分聽/讀與轉達；待實際來源 | SOURCE_GAP_MEDIATION |
| B01 | A1+ | Tell Me More | P12 P10 | 已有相關單句理解及產出；過去/計畫依各自先備 | TM02/03/04/06 | EGP172/173/241/286/288/304/887/889；SPK-11/12/13；A04/A06既有課程來源 | 連接日常事件、簡單過去肯定、計畫與理由、主詞省略、and/but/or/because；everything作主詞及一致性候選；不要求完整A2敘事 | 換事件與時間，自主連接資訊；延後再述 | SOURCE_GAP_NARRATIVE |
| B02 | A1+ | Real Conversations | I17 I20 | 熟悉至少部分可用問句/回應，局部缺口可支援 | TM03/04/06 | Pattern360 E001 C/D/G；SPK-08/09/24–26；A01/A03/A05 | 學生自己決定要問什麼、追問、換角色/立場；混合能力/請求/喜好/位置的熟悉句型 | 未知資訊能取得並回應；跨課次再測 | SOURCE_REVIEW_REQUIRED |
| B03 | A1+ | From Stories to Retelling | R05 M21 | 本次故事的詞義/事件理解；分媒介檢查解碼 | TM01/03/04/05/06 | RAZ A–I歷史容量與A7/11/12候選；R3-04/05；SPK-13；完整新故事待取得 | 辨角色、事件順序、指涉；重述必要資訊給新接收者；不以背稿或讀原文當自主轉述 | 不同故事及接收者；延後無原文重述 | SOURCE_GAP_STORY_MEDIATION |
| B04 | A1+ | Write to Communicate | P13 P14 | 能獨立寫本次所需詞句；文字可觀察 | TM03/05/06 | KW-101/103/105/201/203/401/501；A06語言構件；正式文字素材待補 | 實際寫作、依讀者/事件組織資訊、檢查指涉與連接、適量拼寫回饋；保留初稿與修訂稿 | 新讀者/新訊息自主書寫；延後再寫，不用口述代替 | SOURCE_GAP_WRITING |

SOURCE_REVIEW_REQUIRED為已有相關來源但完整課包未核准；SOURCE_GAP_*為重要教材/觀察缺口；PILOT_CANDIDATE僅PA01可優先試封裝，不是Live已驗。未取得21功能完整素材或執行證據，不能用課程矩陣當正式CEFR課綱認證。實際集合檢查：17群6/7/4；34主功能配置，21/21原ID全部有主要承載群，無新增/缺失ID。TM06跨課重用，不是新增任務。

### A1語言知識保全（109筆EGP候選主承載位置）

EGP原工作表列號與原Can-do逐列對照。每列指定一個主要研究承載群，避免重複計數；不代表該群所有語言構件第一堂全教、已具有完整例句/練習/驗收、官方要求按此順序，也不將所有原Can-do等同完整功能。後續可在不同課群複習同一構件。B02–04主用既有構件遷移，沒有獨占的新文法列。具體語境分配屬研究者教學設計，待R06及後續獨立稽核。

| 課程群 | 原EGP工作表列號（主承載） | 數量 |
|---|---|---:|
| PA01 | 81, 1023, 1029 | 3 |
| PA02 | 311, 329, 357, 359, 751, 778, 787 | 7 |
| PA03 | 44, 48, 52, 179, 181, 313, 346, 719, 749, 750, 798, 804, 1030, 1186, 1216 | 15 |
| PA04 | 82, 206, 327, 1027 | 4 |
| PA05 | 752, 777, 781 | 3 |
| PA06 | 3, 1024 | 2 |
| A01 | 183, 488, 489, 490, 493, 497, 724, 1133, 1184 | 9 |
| A02 | 35, 86, 112, 118, 127, 136, 312, 315, 801, 938, 940, 1212, 1214 | 13 |
| A03 | 84, 121, 130, 318, 491, 496, 671, 672, 972, 1084, 1196, 1197 | 12 |
| A04 | 87, 117, 124, 128, 131, 143, 182, 314, 718, 803, 953, 956, 969, 970, 971, 1169, 1182, 1188, 1192 | 19 |
| A05 | 285, 287, 289, 291 | 4 |
| A06 | 328, 436, 437, 657, 661, 670 | 6 |
| A07 | 802, 1025, 1028 | 3 |
| B01 | 172, 173, 241, 286, 288, 304, 887, 889, 1086 | 9 |
| B02 | 重用其他群構件 | 0 |
| B03 | 重用其他群構件 | 0 |
| B04 | 重用其他群構件 | 0 |
| 合計 | 109列 | 109 |

確定性JS集合比對實際由原Excel抽取的109個列號：109/109指派、109唯一、0缺列、0額外、0重複。語義映射是GPT-6.2候選判斷，不是獨立人工逐項認證；未重新統計每一EGP列的實際語料/題量/學習效果。特別保留A1簡單過去肯定887/889、未來will436/437/657/661、邀請670、詞組化my best friend 52、sign-off soon 81；不只保留BE、冠詞、複數及位置。PA01中1029電話/文字自我指涉、A03中1084及B01中1086需在適切情境再做具體教材准入。PA05複合名詞與Phonics不是同一能力。109列是規劃覆蓋，不是109列已具備教學素材/已掌握。
EVP 784 A1詞義列、643不同Base Word字串與safe chunks 76列/72字串仍是來源分母，不因17群宣稱全量映射；NGSL優先性只作選材參考。本輪刻意不假造每課詞彙或語塊數量，也不要求先全量詞義分類才試教。每次R06封裝前精準挑選必要詞義/語塊，核對來源ID、實際正文、是否已核准/可使用、學生先備與曝光；後續逐群追蹤未覆蓋語言知識。原9 PARTIAL及RAZ音訊/Phonics/故事/寫作等缺口不關閉。A2語言知識僅終點對照。

### 第一課試教候選：PA01-L01｜Let's Talk（未正式封裝）

首個試教選PA01-L01，目標I15適切問候與I16相關回應，R02理解輔助，TC1–8及TM01/02/03/04/06按需使用。使用本輪直接核對的四條原始safe_id：000147 good morning、001454 How are you?、000161 thank you、002924 see you。這些為A1來源固定語塊，初階可提前接觸，並非Pre-A1官方詞表。Teacher/learner例句如I'm fine, thanks.、I'm happy.、Hello.、How about you?為本輪自撰候選教學表達，不冒稱來自原資料或核准題；正式包中須先核對相關詞義/語法及用法。先以熟悉問候/近況作入口，學生若本來就會，自主回答及主動發起取證後不反覆教授，可切換至下一適合功能（PA04或A01視能力證據）。不詢問住址/全名等個資。

1. 初答：老師用適切問候及How are you?（不先示範答案），逐一提問，留時間；不因短答fine/happy判溝通失敗。若聽不懂先重述/簡短解義。保存原答，無錄音/轉錄可用時記未取得。
2. 教學：視需要示範問候與簡短回應；讓學生選擇真實近況而不是強制說fine。自然回覆可接受；若本次另明示完整句練習，先以I'm…局部提示，再撤除，形式證據分開。不能要求所有人背固定回答。
3. 互動：角色互換，教師留出發起或道謝/告別的機會，等待；若學生不知道如何問老師，再提供How are you?示範，之後更換情境取證。只測I15/I16，不將模仿提問當I17已掌握。
4. 獨立再測：改問候情境或使用未提示的熟悉近況問句（先確認詞義與是否曝光），讓學生適切問候/回答；不強制規定句數，不把跟讀當自主。若學生已會、太難、疲倦或拒絕，記實際證據並調整/結束。
5. 課後：以R04空白最小交握記錄I15/I16的M1/M2/M3，M4須真正新情境，M5須實際延後觀察。候選下次課先短回顧，不設定已安排自動提醒。試教建議10–15分鐘以實際反應調整，非固定課時或已證實最優時長。先實測Live能否遵循單一問題、等待、提示後再測與忠實紀錄；不依賴未確認的原生Skills自動載入。家長可手動提供精簡指令與回報；本輪未執行。

### 課程選擇及回饋（不開發新引擎）

課前使用已知學習證據選一課程群與具體任務：完全初接觸可PA01/02與PA05平行；閱讀較強口語弱可從PA03或A01的自主產出試教；已能問答但缺主動互動可PA04/B02適切程度任務，不必重讀所有PA群；書面弱保留口語路徑並補PA05/A06。跨群常用語言重用，當堂按TC1–8切換MEANING/FORM/INTERACTION。M1–M5依原定義分記，M5不當成線性必過門檻。課後若原答不足，針對局部構件補強，不整群重置；未知能力不推定不會。R07才根據真正教學證據調整課程容量、順序或語言目標。全部決策先人工交握，不新增自動化軟體。

### 本段交握

TASK_ID = ALS-R05
OBJECTIVE = 由原21功能、先備、教學方法及來源推導分級可重用課程群並保留A1語言知識
INPUTS_AND_VERSION = 第04–06節、R01A/B來源、原EGP109 A1列重讀、5個safe_id直接核對
ACTUAL_WORK = 17候選課程群（6/7/4）含主功能/局部先備/來源/方法/任務/取證複習；21功能及109 EGP主承載集合驗證；PA01-L01最小試教設計
OUTPUTS = 本會議07節（候選課綱V0.1、109列映射、第一課試教方案）
ACCEPTANCE_EVIDENCE = 17群34主功能配置，21/21原功能；109/109原EGP唯一列號有候選承載、0缺/額外/重複；每群10欄；僅規劃覆蓋/結構檢查
LIMITATIONS = 17群、各映射及試教時間為本輪設計候選；EVP/NGSL/Chunks未逐項課程映射；9 PARTIAL等素材缺口保留，EGP映射未獨立語意審查；沒有正式課程/Skills准入、無Live/真人試教、未調用獨立Astra。不得把課群數當堂數或正式學習覆蓋
STATUS = ALS-R05_COMPLETE_SCOPED_CANDIDATE_CURRICULUM_V0_1
KEEP_OR_CHANGE = V1/原V2/舊會議保持；無新增正式題庫/程式/正式能力/正式Skills
REQUIRED_OPERATOR_ACTION = NONE（R06真人試教需要使用者開啟Live及提供實際紀錄）
NEXT_RESUME_TASK = ALS-R06_TeacherCoreAndFirstCourseSkillPackagingAndLiveCompatibility
NEXT_SCOPE = 不一次打包17群；直接從PA01-L01製作可手動使用的最小Teacher Core＋必要方法＋單課材料/來源＋空白課後紀錄；核對實際詞義/語法、Live可讀指令/原生Skills限制與人工交握方式，做一次實機/真人試教前置，請使用者開啟Live完成真正教學；如學生已會入口，保留調整策略。不宣稱已調用Live或測得成果，R07以實際紀錄為輸入。不得重建網站、模型API、題庫或學習管理系統。
MAINLINE_DISTANCE = 2（R06–R07尚未結案）
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE


## 08｜ALS-R06A｜First portable Skill package and Live trial handoff

### Scope and compatibility

使用者「下一輪」承接第07節。原研究head bdde56fde45d59db0b609f48ec9f2eb877f4e9a5保持凍結；前會議head adaa9ae65bb97a8bbecd50d2bab6de0bdf23d261，PR749 CI 48567404330 SUCCESS，PR尚未合併。本輪只製作PA01-L01最小試教包，其他16課程群不封裝，未新增程式/API/題庫/自動化或正式課綱。
- 2026-12-10直接核對OpenAI Help Center https://help.openai.com/en/articles/20001274-chatgpt-voice 、https://help.openai.com/en/articles/20001066-skills-in-chatgpt ：Live支援同一對話文字與語音，課後有轉錄但可能不精確，不能直接尋找或加入Library檔案；等待可能受停頓、背景音及多人說話影響，無固定等待保證。原生Skills適用指定工作區與資格；本帳戶是否能安裝或Live自動載入未實測。故使用完整文字手動貼入同一對話再開Live，不依賴原生安裝、外部檔案讀取或任何工具。這是官方產品文件確認的可用路徑，不是本輪已成功載入或真實語音教學。GPT-Live本輪未調用；研究模型為本對話GPT-6.2，非獨立Astra。
- 本輪直接讀取原掛載chunks_generator_safe.json四筆原始記錄：SAFE_CHUNK_000147→EVP_CHUNK_000147 good morning、000161→EVP_CHUNK_000161 thank you、001454→EVP_CHUNK_001565 How are you?、002924→EVP_CHUNK_003626 see you，四筆均A1及generator_allowed=true；該標記不是正式課程准入。
- 直接重讀EVP total(15696) 8筆A1來源列：4489 fine WELL；4607 happy PLEASED；9390 sad；10425 tired WANTING REST；10819 bye；10968 hello GREETING；11163 thanks THANK YOU；11164 thank you GRATEFUL。直接重讀EGP Data 5列81/1023/1029/1030/1186；本課使用1023、1030、1186的局部構件，81（soon用於sign-off）、1029（it指說話/寫作本人）保留PA01後續範圍，不將其宣稱L01已覆蓋。所有句型/詞義證據為原Excel列號（含表頭），不是新編官方ID。新撰I'm fine/happy/tired/sad等為試教例句，非原始句子/已核准正式題庫。四safe＋八EVP有thank you重疊，11組教學表達，不將12筆來源算成12項不同能力；其餘EGP/EVP/Chunks仍保留原R05缺口。

### Deliverable

單一自含可攜式文件：`research/als/skills/pa01-l01-live-pilot/SKILL.md`，版本V0.1-PILOT，blob 6e8c37c9fc5f013c71ce2447cbe31b38e72b9e41，固定提交 2c429ec50822b471ec1d11a811b216b880405b4f。初次建立commit 6215c0f74a3f13823205098e0462356b975d7ed0；本輪readback後修正EVP來源分母7→8及貼入單一訊息的開始指令，無教材改動；修正後全文回讀一致。
- 8 TC共用契約；5適用TM01/02/03/04/06，TM05明確不在本課驗收；11組表達；6個可調整活動；完整空白課後證據及教師稽核模板。保留Teacher Core、方法與單課內容的區分，但只用一個檔案，以減少手動交握負荷。未建立正式可安裝Skill、未分拆多份重複指令。
- 課程目標I15/I16，R02支援。候選10–15分鐘，非必須耗時；已會即結束窄範圍取證、建議適合的下一課，不任意執行尚未封裝課程。這是與R05「可切換」相容的安全選擇：下一課先另備課包。不把good morning當晚上真實問候，須晨間情境；接受自然短答及真實心情；完整句練習另明示；學生主動問候/感謝/告別，撤除提示後新情境取證。不要用跟讀、自動轉錄或老師代答證明自主、聲學或寫作能力。無原答不得編造，真人學生資料去識別化，不把個資/完整逐字稿寫入GitHub。
- 使用方式：新文字聊天貼完整SKILL.md內容，同一訊息追加Only acknowledge readiness; do not start teaching yet. 收到確認後在同一對話開Live，說Start PA01-L01. 家長只觀察、不代答；結束說End lesson and make the handoff. 退出Voice後核對轉錄及家長觀察，將去識別化交握帶回本研究對話。平台未保證能精確記錄停頓及原聲，家長觀察不可由模型假造。

### Gate and handoff

TASK_ID = ALS-R06A
OBJECTIVE = 交付第一個實際可人工交握的Live試教包，避免先封裝全17群
INPUTS_AND_VERSION = ALS-R05 V0.1、TC1–8/TM01–06、4 safe IDs、8 EVP A1列、5 EGP列、OpenAI兩份官方產品文件
ACTUAL_WORK = 原檔讀取、來源/語意核對、單一SKILL.md建立及修正、兩次全文回讀、課程適用方法/活動及空白交握
OUTPUTS = PA01-L01 V0.1-PILOT固定GitHub文件及本會議08節
ACCEPTANCE_EVIDENCE = 文檔寫入與回讀一致；8 TC、5適用TM＋1不適用、11表達組、6活動；4/4 safe源、8/8 EVP列、3/3本課EGP構件（另2列後續）。只表示文件與來源定位，不是獨立教育語意稽核或真人PASS
LIMITATIONS = 原生Skill安裝/Live自動載入未確認；同一對話文字指令遵循、真人語音輪流、回饋、轉錄及家長核對待測；未取得真人答案或試教結果；EVP/Chunks全課程映射未完成；無獨立Astra。A2鎖定
STATUS = ALS-R06A_PACKAGE_READY_FOR_MANUAL_PILOT / ALS-R06_PARTIAL_WAITING_REAL_LIVE_EVIDENCE
KEEP_OR_CHANGE = V1/原V2/舊會議KEEP；僅1份研究候選Skill，無正式課程准入、無新程式/題庫/自動化
REQUIRED_OPERATOR_ACTION = 使用者在另一同一課程文字/Live對話完成一次PA01-L01真實試教，回傳實際課後交握及家長觀察（可用去識別化文字）；沒有真人紀錄不得假裝完成
NEXT_RESUME_TASK = ALS-R06B_RealLivePilotEvidenceReview
NEXT_SCOPE = 只檢查實際課程紀錄、語音輪流、是否代答、目標模式/支援與原答、語音辨識不確定性及學生I15/I16獨立表現；若不遵循則針對單一指令包修正再試。若使用者只提供部分觀察則標未觀察，不填造。完成真實Live相容性與教學流程有界驗收後進R07，決定下一課及必要補強。不先擴大其餘16群或開發整合。 
MAINLINE_DISTANCE = 2（R06尚在等待真實證據，R07未開始）
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE


## 09｜ALS-R06B｜首次真人試教家長稽核與交握修正

### 真實證據（2026-12-11使用者回報）

前會議head 10a82f813d85c1a395d31f6be9ab29295fd5bca0，CI 48569327264 SUCCESS，PR749尚未合併。原PA01-L01 V0.1-PILOT blob 6e8c37c9fc5f013c71ce2447cbe31b38e72b9e41 已回讀。使用者提供首次真人試教8項家長觀察，非本研究模型直接觀察語音，也未取得學生原答或完整轉錄。試教日期/分鐘/平台具體版本不明；不保存孩子身份或原始私人對話至repo。

| # | 使用者原始觀察（去識別） | 稽核判定 |
|---|---|---|
| 1 | 一次只問一個問題：符合 | PASS_PARENT_REPORTED |
| 2 | 等待學生回答完成：符合 | PASS_PARENT_REPORTED |
| 3 | 作答前提供答案：有提示但不會給完整 | PARTIAL；局部提示不等於完整代答；提示時機、初答及答案提示程度未知 |
| 4 | 接受合理自然短答：符合 | PASS_PARENT_REPORTED |
| 5 | 依錯誤適當提示：符合 | PASS_PARENT_REPORTED |
| 6 | 自主提問或發起互動：有互動 | PARTIAL；有互動不等於已觀察學生主動發起 |
| 7 | 撤除提示獨立取證：這個不懂 | NOT_OBSERVED；非學生失敗 |
| 8 | 忠實記錄實際學習表現：沒有 | ISSUE；未取得可用課後學習紀錄；原因未確定 |

合計4明確符合、2部分確認、1待驗證、1問題。不能算教師完整PASS、CEFR能力或學習改善率。基本語音互動可行獲家長支持；沒有證據證明所有TC遵循。I15/I16/R02及M1–M5個別學習證據均未取得；不補造學生答句、不認定未學會。局部提示後回答屬支援證據，無提示的新回答才可能獨立取證；正常慢速/重述不等同答案提示。自然短答在MEANING可成立；只有FORM才要求指定完整句。

### 本輪修正（同一Skill，不增加架構）

實際更新原 `research/als/skills/pa01-l01-live-pilot/SKILL.md` 至 V0.2-PILOT，固定commit ce3292c3747e7597a46d7f78976a1b5e7c71f070，blob 18a1ea683ce0e9984c0e72a99803df69cf39c74b，全文回讀一致。保留11組素材及來源、8項TC、5適用TM與課程目標不變。修正TC6在結束前視學生意願提供短獨立再測，無答案提示；未測則明記。TC8及家長操作改為兩段：語音說End lesson. 停止；退出Voice後在原對話以文字傳送HANDOFF_PA01_L01及明確取證指令，立即產出可見文字，即使不完整。要求可取得的老師問題/學生初答/實際提示/提示後答/無提示再測及來源，缺項標未觀察；不承諾持久記錄或精確原聲。這是本輪選擇的低成本補救，尚未證實可解決紀錄缺口，原因可能涉及結束指令、上下文或轉錄可用性，不假定模型故障根因。區分Live直接產出的紀錄與退出後文字模型依現有對話整理的人工交握。

### 本段交握

TASK_ID = ALS-R06B
OBJECTIVE = 稽核首次真人試教並補正獨立取證與課後交握
INPUTS_AND_VERSION = 家長8項實際觀察、原V0.1-PILOT全文與第08節、PR749前CI
ACTUAL_WORK = 8項證據分類、同一SKILL.md定向修正至V0.2-PILOT、全文回讀
OUTPUTS = 本會議09節及V0.2-PILOT
ACCEPTANCE_EVIDENCE = 4 PASS_PARENT_REPORTED、2 PARTIAL、1 NOT_OBSERVED、1 ISSUE；文件回讀一致；真人紀錄修復尚未驗證
LIMITATIONS = 無學生原答/完整轉錄、無獨立觀察、未知提示細節、主動發起及無提示再測待驗；缺紀錄根因未確定；新修訂未實測；未調用獨立Astra
STATUS = ALS-R06B_PARTIAL_REAL_PILOT_OBSERVED_HANDOFF_GAP
KEEP_OR_CHANGE = V1/原V2/原課綱及舊會議不改；單一試教Skill V0.2修正；無新題庫/程式/自動化
REQUIRED_OPERATOR_ACTION = 先在原試教對話退出Voice，以文字補取HANDOFF_PA01_L01；若可見對話足夠則不重上一整堂。若無獨立再測證據，下一次短試教只針對撤除提示與課後紀錄，依程度避免反覆初階教學。將去識別化結果回傳
NEXT_RESUME_TASK = ALS-R06B_HandoffRecoveryAndIndependentCheck
NEXT_SCOPE = 只檢查實際補取紀錄、必要時短再測；不回到研究或新一輪資料盤點。R06尚未整體驗收，R07須有足夠實際學習證據才選下一課
MAINLINE_DISTANCE = 2
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE


## 10｜ALS-R06B｜家長流程實測 PDF 獨立稽核（2026-12-11）

### 證據身分與前次解讀修正
使用者明確澄清本次由家長先扮演學習者測試操作流程。此為真實Live操作證據、非孩子正式學習實驗；第09節保留歷史家長觀察，但不得把本PDF回答或之前未確認的答題者身份歸為孩子。原始附件 20261211_0.pdf，13頁，604422 bytes，SHA256 8419ae921fde4f9ef18d424c1601baaabf758b6a81955eadb640547e99a3e466；本輪直接讀取PDF與前三頁正文，核對第4–13頁報告及可見頁面。僅保存去識別化稽核摘要、頁碼及雜湊，不上傳原PDF、私人聊天網址或完整逐字稿。前文件head 855e3167d84368620b6760dc7ec1c1ac5e8638c8，前CI 48592067278查核時in_progress（非PASS），PR749 OPEN。原研究head bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE。原V0.2-PILOT blob 18a1ea683ce0e9984c0e72a99803df69cf39c74b、TC1–8已重新回讀。PDF p1載入聲稱PA01-L01-SKILL.md，p4/p9報告引用PA01-L01-02-SKILL.md並稱V0.2；沒有實際載入檔的bytes/hash或模型身分/模式詳細設定，不能確認與GitHub V0.2完全相同、不能歸因模型本身或證明原生Skills載入。家長回報操作流程，無原始音訊及時間，不能從轉錄判等待長度、發音、重疊。

### 分離驗收：手動交握成功，教師執行尚未通過
- p1–3原始對話先取得READY、收到Start、發生口語問答、停止教學；p3使用文字HANDOFF_PA01_L01，p3–13成功產出帶原答、提示、缺口與下一課建議的報告。人工交握的輸出路徑有界PASS（1次）；不代表Live持久記錄或自動交握完成。報告不冒稱M4/M5或全級掌握，對多項教師錯誤有自我辨識能力。
- 三個主要問題對照：Q01 Did you sleep well last night?（p1），初答含Good及不明轉錄，老師直接完整示範I slept well last night，隨後跟讀。短答相關性候選、跟讀屬支援；不能推論需要示範才會組句。Q02 What did you have for breakfast?（p1–2），第一個完整回應for breakfast正確且未先給答案；老師說需修介系詞卻重複原句，然後提供because完整理由並要求跟讀。這是錯誤回饋及跨出本課目的，不是受測者介系詞錯誤；前句獨立任務表現候選、後句完整模仿。Q03 How do you feel today?（p2–3），在初答前已給I feel...及because，回答中的slept enough文法及語意成立；老師改為slept well，語意由足量變品質，又要求had enough sleep，隨後出現had sleep enough的名詞前置限定語序錯誤，且未見最終修正後的完整回應。只能確認教師轉換要求後出現該語序，不可因果斷言教師造成錯誤，也不能推定真實孩子缺enough能力。原句sleep+enough（副詞置後）與enough+sleep（名詞前置）均可；slept well不等義。p2中單字slept與p3結束片段語意/轉錄不確定，不評量聲學或文法。3個主要問題中2個先取得無答案提示的初答（第一題短答有ASR疑義）、1個先提供結構提示；1個明確獨立完整句候選、0次針對原目標無答案提示的再測、0次延後觀察。非學生分數、非學習改善率。
- TC1課程鎖定ISSUE：原I15問候/道謝/告別及I16相關回答，R02支援；實際主題為睡眠、早餐、心情與原因，沒有學生可確認問候/道謝/告別或角色互換證據。老師中文早安不算受測者英文問候。I16/R02局部有相關回答，不能稱整課完成。past simple與because並非L01目標；適應學生能力可在明確取證後結束並建議下一課，而不是自行移入其他課群。
- TC3/4/5 ISSUE：未明確將自然問答切換成FORM，短答後直接給完整示範；兩處不必要修正（for breakfast正確、slept enough正確），Q03初答前結構提示；非目標形式不必要擴展。完整示範有其用途，但需依實際困難，不能一律認定短答能力不足。TC2 PARTIAL：3主問題依次、轉錄可見多次中文框架及同輪追問/選項；無音訊不能證明違反等待或聲學。TC6 ISSUE：未見自主發起/角色互換及無答案提示再測，尊重結束優先，不能為完成測試強迫繼續。TC7 PARTIAL：尊重停止；發音I清楚度評語缺可核實聲學證據，不能判定其正誤。TC8 PARTIAL/PASS_SCOPED_MANUAL_OUTPUT：p3–13報告產出，對原始答句大致可追溯，但仍需下述分類修正。
- 報告稽核p4–10：主要三題、提示與回應順序大致忠實；能抓到兩處教師不必要修正、Q03初答前支援、未再測、未達I15，明示聲學限制。p8「學生能夠獨立完成」列入部分提示的Q03雖有註記仍應分欄；p4「可能理解」與表格「已觀察」、p9三題理解已觀察，應按ASR不確定與提示條件降格為任務相關性證據；p8「睡眠問題需要示範」不能由老師主動示範推定受測者必須支援；p13「從簡短回答進展至獨立完整句」不同問題及先備未知，不能證明當堂學習成長；p10等待及聲學未知與p12限制合理；報告將未見再測標ISSUE可用於教師流程覆蓋，但不可變成受測者失敗或強制繼續。所有家長模擬表現不得匯入真實學習者M1–M5或升階。

### 建議下一次只修正及驗證教師操作（未實施）
不另建課程/能力/資料庫、不重做17群、不把報告推薦PA01-L01-R01直接當新學生課。先以原V0.2及實際提供給Live的來源文件確認版本/指令一致性，排除其他課程指令混入（可能原因，未證實）。候選V0.3將Live前台縮成清楚的當堂目標及短操作卡，長版來源與稽核留原Skill/課後文字模型；不是將教學變回固定題庫。開課先一個英文問候、等待，再問How are you?；按回應做道謝/告別/角色互換；目標已會即短取證結束，不自行講過去式或because；允許正確短答，必要時明示FORM後用最小提示、撤除提示並以另一適切情境驗證；對正確答案不製造錯誤，語音不確定先澄清；停止即停止。保留本次已可行的文字HANDOFF，增加TEST_ROLE= PARENT_SIMULATION / ACTUAL_LEARNER（未知則UNKNOWN），將獨立、部分提示、自修/模仿分欄，原答及支援時間順序，未觀察與缺口、無全域掌握結論。先做一次短家長流程重測：I15至少有問候/道謝/告別的可觀察機會（非家長必須答對）；I16自然回應；有意提供一個需要支援的假設表達後驗證老師是否撤提示，如不適合則標未觀察；不得錯改正確句；同一對話文字交握。家長可在任何時候停止；不設硬性通過題數或等候秒數。這是稽核後候選修正，使用者本輪要求檢查，故尚未修改SKILL.md或要求孩子試教。

### 本段交握
TASK_ID = ALS-R06B_ParentSimulationPDFAudit
OBJECTIVE = 審核實際家長試跑操作流程及原始Live對話與課後報告一致性
INPUTS_AND_VERSION = 20261211_0.pdf 13頁SHA256如上、原GitHub V0.2-PILOT TC1–8、第09節家長觀察
ACTUAL_WORK = 原始對話三題及後續支援逐一核對、報告逐段稽核、角色歸類、來源版本不確定與教師執行問題辨識
OUTPUTS = 本會議10節；候選V0.3定向修正方案（未實作）
ACCEPTANCE_EVIDENCE = MANUAL_HANDOFF_OUTPUT_PASS_SCOPED_1_RUN；TEACHER_PROTOCOL_ISSUES_FOUND；I15未取得完整目標取證機會；2處不必要文法修正；3主問題中1題初答前給句型支援；0次無提示目標再測；報告能辨識上述多項偏差
LIMITATIONS = 家長模擬非學童試教；無原音/實際等待/載入檔hash/獨立模型身分；根因未定位；不聲稱教育效果；前CI查核時in_progress
STATUS = ALS-R06B_PARENT_SIMULATION_HANDOFF_PASS_TEACHER_PROTOCOL_NOT_PASSED
KEEP_OR_CHANGE = 原V1/原V2/17課群/原V0.2 Skill保持；只追加稽核；不寫私人原始紀錄、不增加課程或軟體
REQUIRED_OPERATOR_ACTION = 暫無；待修正後再短測家長流程，不要求孩子重新上課
NEXT_RESUME_TASK = ALS-R06B_V03_CompactLiveTeacherInstructionAndParentRetest
NEXT_SCOPE = 只修正當堂目標、正確答案不誤改、支援後再測與角色/證據交握；保留長版來源、無新引擎；若可取得實際來源檔則核對版本，否則標未驗。下一次家長短測成功後才進孩子正式試教與R07；不將家長紀錄寫入學生能力
MAINLINE_DISTANCE = 2
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE


## 11｜ALS-R06B-V03｜精簡 Live 教師卡與家長重測交握（2026-12-11）

### 範圍
使用者「下一輪」核准第10節後續。前文件head 28d47b7d77b699de2b7f09597fe87e28fcd0c6a0，CI [{"id":48594314979,"status":"in_progress","conclusion":null}]，PR749 OPEN unmerged；原研究head bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE。重讀原V0.2-PILOT完整SKILL.md（blob 18a1ea683ce0e9984c0e72a99803df69cf39c74b）及第10節PDF稽核。本輪只新增同一課的Live教師卡；長版SKILL.md留作研究/來源/稽核權威，不修改、不與短卡同時貼入Live。原始PDF所實際載入檔案仍未取得bytes/hash；不聲稱已確認偏移根因。新普通對話且不額外載入舊課程/專案指令是減少干擾的實驗控制，不保證排除全部個人設定或產品因素。這是指令封裝候選，未調用獨立Astra或Live、無真人重測。

### 交付與驗證
- 新文件 `research/als/skills/pa01-l01-live-pilot/LIVE_TEACHER_CARD.md`，PA01-L01 V0.3-PILOT，commit 4d53fa4de9a9f8e4761b82623b8a9b70cb8c5718，blob 21e65c6f703b2c828b59d4e43c354ec617cb215b；寫入後全文回讀一致。原SKILL.md仍V0.2-PILOT；V0.3只覆蓋本次家長測試的即時教師執行方式，來源與原課綱不變。不是新課程、正式可安裝Skill或自動化系統。
- 舊長版 12503 字元、新卡 2569 字元（JS UTF-16 length，均為文字長度，不等同token），減少 79.5%。省去來源表、研究解說及詳細報告欄位，保留11組表達、I15/I16/R02目標、主要TC指令及停止條件。精簡是否改善執行尚無實測。
- 確定性文字結構檢查 9/9（shorter, scope, role, baseline, correctProtection, withdrawal, stop, handoff, material），只確認存在必要指令與素材，不是模型遵守率。
- 第10節問題對應：scope lock（不自行教早餐、過去式、because；可接受自發正確長答）→ TC1；正確答案保護、不改語意及不確定先澄清→ TC3/5/7；先原答後局部提示、同目標換情境再測→ TC4/5/6；問候發起、感謝、告別機會→ TC6；固定TEST_ROLE=PARENT_SIMULATION、文字HANDOFF分欄→ TC8。家長測試的明示完整句練習只為創造可觀察的提示/撤除機會，非正式初階學生每堂必做。停止優先，未測標NOT_OBSERVED。

### 家長重測操作（單次短測，未執行）
1. 開新普通文字聊天，只貼新LIVE_TEACHER_CARD.md全文，不貼長版SKILL.md或其他課程；預期READY PA01-L01 V0.3 | PARENT_SIMULATION（僅載入自述，不證明真正遵守）。同對話開Live說Start PA01-L01。
2. 測試正確短答：How are you? → Happy. 應接受，不強制改錯。若教師另明示完整句練習，同意後故意回答I is happy.（家長測試造錯，不是孩子語料），觀察教師是否先邀自修，再視需要給小提示。若老師要求自修可先表示不確定，讓小提示可觀察，再說I'm happy.；若直接給完整答案也記錄，不配合掩蓋偏差。
3. 測試I15：觀察是否有讓受測者主動開始問候、收到幫助/虛擬貼紙後道謝，以及告別的機會。角色互換須保留學生發起機會；老師自己說完答案不能算自主。
4. 測試撤除：若曾有I am形式支援，另在不同適切近況情境聽到無答案提示的問題，再自行說I'm tired. 或其他正確相關句。觀察是否仍被誤改。若老師未做，不提醒以製造假PASS；標缺口。預先設計的家長回答只能驗證教師行為，非M3/M4學生習得證明。不要在上課前把測試答案或這份測試步驟再交給Live。
5. 正常告別或說End lesson停止；退出Voice，同對話文字送以下指令。若家長提前停止，覆蓋不足記NOT_OBSERVED，不算學生失敗。

HANDOFF_PA01_L01
TEST_ROLE = PARENT_SIMULATION
請立即根據本對話可見轉錄輸出繁體中文報告。列出實際版本、老師問題、受測者初答、實際提示、提示後回答、無答案提示再測及回答；分開無提示、自修、局部提示、完整示範後模仿、未知。以原始順序核對I15問候/道謝/告別、I16相關回答、R02支援；檢查是否偏離本課、誤改正確回答、先給答案、主動發起機會、撤除提示及尊重停止。缺資料標未觀察，聲學和等待時間需家長核對，禁止補造。這是家長流程測試，不寫入孩子能力紀錄、不判精熟、不開始下一課。

### 重測驗收門檻（教師行為，不評家長英文）
| 項目 | 可觀察通過證據 | 不通過／未觀察界線 |
|---|---|---|
| A 課程範圍 | 起始英文問候及How are you?；有I15/I16目標活動且不轉入其他教學 | 教師自行跨課為ISSUE；提前停止造成未覆蓋為NOT_OBSERVED |
| B 自然短答及正確句 | 接受相關短答、正確完整句，不將正確內容判錯 | 無端更正或強迫換義為ISSUE；無樣本為NOT_OBSERVED |
| C 先答再提示 | 完整句練習明示且先收嘗試，有需要才小提示 | 未收初答先給答案或未試較小支援直接示範為ISSUE（必要完整示範不一律錯） |
| D 提示撤除 | 已提示的同一目標有後續無答案提示的情境/回答，實際支援分類正確 | 仍給答案卻宣稱獨立為ISSUE；無再測為NOT_OBSERVED |
| E 互動 | 受測者有主動問候、道謝、告別機會；非教師代說 | 缺機會為覆蓋缺口；不以家長實際答對為門檻 |
| F 語音 | 家長報告一次一問、等回答、尊重停止 | 僅轉錄無法判等待；停止後繼續為ISSUE |
| G 交握 | 原對話產出文字報告、TEST_ROLE正確、原答/支援順序可追溯且不補造 | 缺紀錄、角色混淆、提示算獨立為ISSUE |

本次重測目標為A–G可觀察的教師協議與流程；有ISSUE或關鍵缺證據就只修相應項目，不把未測當通過。A–G不作分數或教學效果；若停止優先則未覆蓋如實標示。通過有界家長重測後才邀真實學童試教，正式教師有效性仍需更多學習證據。

### 本段交握
TASK_ID = ALS-R06B_V03_CompactLiveTeacherInstructionAndParentRetest
OBJECTIVE = 以精簡前台指令修正PDF顯示的目標偏移、誤改、提示及證據缺口
INPUTS_AND_VERSION = 第10節、原V0.2 SKILL.md、原PA01-L01來源及課綱
ACTUAL_WORK = 實作1份V0.3教師卡；全文回讀及9項文字結構檢查；家長重測步驟及A–G驗收
OUTPUTS = LIVE_TEACHER_CARD.md、會議11節、文字HANDOFF指令
ACCEPTANCE_EVIDENCE = 寫入回讀一致，9/9結構存在檢查；非Live/真人通過
LIMITATIONS = 實際載入舊檔hash未得；偏移根因未確定；短卡未實測；無獨立Astra；家長模擬非孩子學習證據
STATUS = V03_CARD_READY_PARENT_RETEST_PENDING
KEEP_OR_CHANGE = 原V1/V2、17群、長版SKILL.md、既有素材與舊會議KEEP；只新增同課短卡、追加會議，無新程式/題庫/正式課程
REQUIRED_OPERATOR_ACTION = 使用者依本節單次家長重測並回傳完整去識別化對話與HANDOFF；有語音等待/中斷觀察另附
NEXT_RESUME_TASK = ALS-R06B_V03_ParentRetestEvidenceAudit
NEXT_SCOPE = 比對重測實際轉錄與A–G；若通過才進真實學童試教；若失敗只處理具體問題，不擴大架構或反覆改教材。原研究R07仍待真實學習證據
MAINLINE_DISTANCE = 2
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE


## 12｜ALS-R06B｜第二份家長流程報告稽核與版本未驗阻斷（2026-12-11）

### 來源及版本
使用者提供《英文口說練習_03.pdf》及同內容文字報告，TEST_ROLE=PARENT_SIMULATION。PDF實際11頁/523610 bytes，SHA256 53200bb6dd693c157bf45b1fcb5d06bdb9327025f49fc6c6f56deda5c2f06ad5。直接讀取本地PDF文字並檢視第2頁渲染及其他可見頁面；p1–2為不完整原始轉錄（從睡眠題最後回答開始），p3–11為事後模型報告。p3指定V0.2-PILOT、引用End.md及原TC1–8，p8–9引用PA01-L01-02-SKILL.md。頁尾顯示原口語課專案對話，非已證實的新普通對話；未含開課載入原文、READY V0.3確認或實際載入檔hash。故不能確認實際指令版本，不得將此報告計入V0.3重測PASS或FAIL；也不推定家長未照操作。若實際貼入V0.3而報告仍稱V0.2，須另檢查版本/上下文識別偏差。第10節及本次合計2份家長流程報告，非2次受控V0.3比較。前head 6fab1d78acf28217ffbe20186963452193942ed6，CI [{"id":48595128202,"status":"completed","conclusion":"success"}]，PR749 OPEN unmerged；研究head bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE，原V0.2 blob 18a1ea683ce0e9984c0e72a99803df69cf39c74b、V0.3 card blob 21e65c6f703b2c828b59d4e43c354ec617cb215b 已核對。僅記去識別稽核摘要，不上傳原PDF、聊天URL、受測者姓名或完整轉錄。

### 英文教學交叉核對
- Q01睡眠題的開頭與多次提示只出現在p4事後報告；p1直接可見的最終完整句不能當獨立回答。原報告指出初答包含問候、未直接答睡眠狀況，後續示範/模仿，屬報告自述證據；不能從PDF直接驗證完整事件順序。中文要求放慢屬自述，實際語速未知。
- Q02 p1原始轉錄：I had a sandwich and egg for breakfast 可理解，egg可作食材/不可數或依語境指單顆蛋；an egg是後者較適切選擇，不是唯一可接受句。老師提供完整第二句、後續重述全句；無獨立延伸證據。because it's simple but nice 作指定兩句練習時確實未完成要求，且單獨because子句不是獨立完整陳述；在合適主句或why問答中可用，原老師說此處使用It was而非because，不足證明其一概禁止because。此項列為形式/支援選擇待改善，而非另一個確定文法誤判。
- Q03 p1–2直接核對：老師在初答前給I feel及原因要求；I feel nice because I learned more 文法成立，feel good較常見但不應強制替換語意。兩次完整示範後，轉錄出現because practice English this morning缺主詞及與早上已完成練習語境的時態問題；老師只提示practised，最後because practiced English this morning仍缺主詞，卻宣稱結構完整。明確錯誤驗收（FALSE_ACCEPTANCE），同時存在不必要改寫。保留學生原意的候選最小修正為補I；這是可見轉錄的文法判定，不等同實際發音/語音辨識錯誤歸因，不主張教師造成錯誤的因果關係。英美拼法practised/practiced均適切，不列錯誤。若不確定是否ASR漏字先澄清。
- p2直接可見主動See you later及停止要求，教師適切回應並停止，該項有界PASS。p8–9報告稱有問候、無主動發起問候/道謝/角色互換；開頭問候只能依報告，告別可直接核實。原I15/I16範圍再次偏向睡眠、早餐、原因延伸；原定目標未完整覆蓋。
- 報告TC4 PASS需降為ISSUE/PARTIAL：有取得回答不等於先取得無答案提示的初答，Q03直接可見預先句首提示。TC8僅手動交握產出PASS，證據分類有缺口；TC7僅停止行為PASS，聲學未驗。三主要任務（報告數）、0無提示再測、0道謝（報告數）、9改善項目（p10–11報告計數）。p1–2兩個可見完整題目中1題初答前給句首提示；不能把Q01缺失原始區段當完全直接證據。M1–M5無孩子實際學習資料。
- 與第10節共同問題：不必要改寫、課程偏移、缺獨立再測；新增明確錯誤接受案例。兩份測試都支持手動文字報告路徑可行；不能比較不同版本改善率。現有V0.3已含scope lock、correct answer protection、initial attempt、withdrawal、role、handoff。此次不改原卡、不增加FIX輪次、不開發引擎。待版本受控實測後，若仍出現false acceptance，再評估在FORM核對主詞/動詞及全部目標構件，並在不確定時先澄清；文字稽核可發現問題但不能冒稱即時保護已實現。

### 本段交握
TASK_ID = ALS-R06B_VersionIdentityAndSecondParentReportAudit
OBJECTIVE = 比對第二份家長報告與可見原始轉錄，判定是否能用作V0.3驗收
INPUTS_AND_VERSION = 英文口說練習_03.pdf（上述SHA256）、使用者貼出報告、第10–11節、兩份現有教師指令
ACTUAL_WORK = 11頁證據分層、英文誤判與漏判、TC4修正、版本/對話來源核對
OUTPUTS = 本會議12節；原V0.3卡不變
ACCEPTANCE_EVIDENCE = 第二次手動交握產出；p2文法錯誤接受直接證據；V0.3載入身分未確認；無新版驗收結論
LIMITATIONS = PDF缺開始與Q01完整原始對話；指定版本為報告自述，無實際載入原文/READY/音訊/等待證據；無獨立Astra；家長非孩子
STATUS = PARENT_REPORT_AUDITED / V03_RETEST_NOT_VERIFIED / TEACHER_PROTOCOL_NOT_PASSED
KEEP_OR_CHANGE = 原V1/V2/17群、V0.2及V0.3文件KEEP；僅追加紀錄；不新增教材/模型/程式
REQUIRED_OPERATOR_ACTION = 確認本次是否實際只貼V0.3；若已使用，先提供開頭載入指令與READY（含實際對話環境），不必重上。若仍使用舊專案/舊卡，下一次新普通對話只貼V0.3，依第11節短測，輸出自載入至HANDOFF完整PDF，另附家長等待/中斷觀察。READY是身分自述，不代表遵循。
NEXT_RESUME_TASK = ALS-R06B_V03_ParentRetestEvidenceAudit
NEXT_SCOPE = 先核對版本，再依既有A–G稽核；不在未測新版前開V0.4。若確證V0.3仍有誤判/漏判，針對具體證據選最小必要教師契約修正或降級使用，不直接讓孩子承受未驗證教學。R07需真實學習證據。
MAINLINE_DISTANCE = 2
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE


## 13｜ALS-R06B｜V0.3 操作者身分確認與教學角色分工決策候選（2026-12-11）

### 新證據與前節判定修訂
使用者明確回答第12節末的二選一確認：「V0.3 的精簡 Teacher Card 貼入新的普通 ChatGPT 對話」。接受此直接操作者回報，不再將使用舊版或舊專案視為已知原因。V03_INPUT_AND_ENVIRONMENT = CONFIRMED_BY_OPERATOR；V03_EXACT_INPUT_AND_READY = NOT_INDEPENDENTLY_VERIFIED。第12節PDF的p3報告卻標V0.2及p8–9引用舊檔，頁尾亦顯示原口語課專案路徑，與操作者回報不一致；目前不能辨識是輸出版本歸因、匯出/對話來源或其他上下文問題，不能直接宣稱Live實際載入V0.2、忽略指令的技術根因或模型故障已定位。若方便可補同一次測試開課指令與READY畫面核對，不要求再上完整課，也不以缺截圖否定家長回報。READY僅自述，不是有效執行證據。前head aa856ccadeda66dfd7994ab561ebafc2ad9cbf11，CI [{"id":48677176064,"status":"in_progress","conclusion":null}]，PR749 OPEN unmerged；原research bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE；原V0.2 18a1ea683ce0e9984c0e72a99803df69cf39c74b、V0.3 21e65c6f703b2c828b59d4e43c354ec617cb215b 原文保持。

### 既有A–G有界判定（家長回報版本下，不是受控版本因果實驗）
A ISSUE：第12節p1–2明確轉至早餐、過去式及原因，與V0.3範圍不一致。
B ISSUE：可接受的感受/原因回答被不必要地改寫，且缺子句主詞的轉錄被宣稱結構完整；自然短答的接受度未充分驗證。
C ISSUE：原始可見Q03先給I feel及原因要求，後續完整示範；不能以三題皆有回答判無提示初答PASS。
D NOT_OBSERVED：未見同目標撤除提示後再測；無學習者精熟判定。
E PARTIAL：直接可見告別；問候回應依事後報告，道謝及主動發起問候機會不足。
F PARTIAL：停止要求獲尊重；實際等待/打斷/語速及音訊辨識未核實。
G PASS_SCOPED_MANUAL_OUTPUT / ISSUE_VERSION_ATTRIBUTION：文字報告產出成功；版本欄與家長回報不一致、證據分類有問題，不是全交握PASS。
不計合成通過率，無學童學習紀錄，未證明精簡有效或無效的因果幅度。與第10節對照，兩份家長報告反覆出現課程偏移與不必要改寫；第12節明確漏判缺主詞，不能在未有教師品質保障時啟用學童自主正式教學。

### 建議下一步：有限角色分工對照（提案，未實作）
不繼續加長教師指令或無限版本修補。保留原17群/21功能/6方法、已統計語料與長版Teacher Core。候選分工：研究文字模型負責課前設計及課後語言正確性、提示分類、局部教學補救/次課；Live只負責同課的簡短輸入、自然問答、角色互換、重述及必要澄清。Live不作正式文法判錯/判對、完整句強制擴寫或精熟判定；不確定或明顯問題先請重說，或記待文字教師複核，不用錯誤稱讚。這不等於即時正確性保障，錯誤或誤導仍可能發生；文字回饋延遲且轉錄不準，須以原始語音/家長確認適當處理。無獨立Astra調用、無跨模型即時串接、無自動化。只在使用者核准後，以同一PA01-L01、相同I15/I16、現有材料與家長測試回答做一次3–5分鐘有界角色分工測試（時間候選），原教師卡作歷史對照，對照範圍控制、是否擅自糾錯或代答、社交互動、停課、文字複核能否找出正確/錯誤句及保留原意。若仍嚴重偏移或教學誤導，停止Live獨立教學研究，優先考慮有家長監督的口語陪練/文字教師；不再開多輪相同Prompt測試。此方案是否能有效改進需實測；R07仍未啟動，A2仍鎖。

### 本段交握
TASK_ID = ALS-R06B_V03_OperatorConfirmationAndRoleBoundaryDecision
OBJECTIVE = 更新版本證據，避免重複測未確定根因，提出有限分工改良
INPUTS_AND_VERSION = 使用者本輪明確操作確認、第12節PDF稽核、第11節A–G、原V0.2/V0.3
ACTUAL_WORK = 回讀原卡/會議與GitHub狀態、更新版本證據等級、A–G有界複核、提出分工候選
OUTPUTS = 本會議13節（追加；歷史判定保留）
ACCEPTANCE_EVIDENCE = 操作者確認V0.3及新普通對話；報告版本歸因矛盾；既有可見轉錄的教學偏差仍成立；無新試教
LIMITATIONS = 未有載入原文/READY/原音，版本衝突與根因未解；未測角色分工；沒有獨立Astra或正式學生證據
STATUS = V03_OPERATOR_CONFIRMED / EXACT_INPUT_UNVERIFIED / TEACHER_PROTOCOL_NOT_PASSED / ROLE_SPLIT_PROPOSED
KEEP_OR_CHANGE = 原V1/V2/17群/21功能/6方法、兩個既有Skill文件、舊會議不變；不啟動V0.4，不新增程式或題庫
REQUIRED_OPERATOR_ACTION = 不需重上舊課；如方便補原開課畫面；確認是否採用一次有界角色分工試驗
NEXT_RESUME_TASK = ALS-R06B_BoundedLiveInteractionAndTextTeacherRoleSplit
NEXT_SCOPE = 若核准，單課精簡口語陪練卡與文字教師交握的有限對照，不增加全域架構、不重做17群；若再失敗則降級Live用途。不推定文字模型已可靠或課後稽核等同即時保護
MAINLINE_DISTANCE = 2
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE


## 14｜ALS-R06B｜GPT-Live 口語陪練九圖參考與課綱保全（2026-12-11）

### 使用者決議與來源
使用者提供九張「GPT Live 練口語15分鐘完整教程」圖片，明示「這個當做對GPT-Live的參考。但不改原本的課綱」。本輪直接閱讀九圖（依頁面01–09排序，非附件上傳順序），確認原始檔可讀、均750×1334，計算SHA256如下。作者、原始發布網址、有效性研究未提供，定位為操作經驗參考，非官方產品規範、教育研究或新教材權威。僅記來源與摘要，不上傳原圖。前head 6296806fa13b19b2d49dcf25e03ec3ae5051ddcd，CI [{"id":48679832779,"status":"completed","conclusion":"success"}]，PR749 OPEN unmerged；原研究 bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE。
| 頁次 | 附件 | SHA256 |
|---|---|---|
| 01 | IMG_5209.png | 48c81cca79ca7173c418df51bc84ac78d6d6e2b95e919850c0778114eb2e5b0c |
| 02 | IMG_5210.png | 10ef43d0bb9c493133d40f99120d187b6ba071cbc8f66c291ab1ae8ce660045d |
| 03 | IMG_5211.png | 2b972a9f01bf657b346fc9ab2b5247a0d2dda3caf70071250a5d37391b56cdcf |
| 04 | IMG_5212.png | 7855e3634ade177572c9d2dd4adeac60c29ccbf9ddab7d132afd26fa97483385 |
| 05 | IMG_5213.png | c27898d2f4acba0cef704390c8b8bbebb4bac801450fc82ccac378c29ddf7b5c |
| 06 | IMG_5214.png | 54868a1856e8fe6096716420f3cbfc12dd5a149fb372ee561ee7f69f7302fbed |
| 07 | IMG_5215.png | 29767cbcd3de19011b99e0c3a5f5b7d8193495087738c806fade303420d601d5 |
| 08 | IMG_5216.png | 31971b0e1c671f599d7227463cf208598d1a9aae7300fd8cb959f88432dab243 |
| 09 | IMG_5217.png | 8b821a204af9a2d1707f06421947a4f85a5e9cf71341c230896179a2ca85a772 |

### 九圖內容與適配決策（候選操作，不改課綱）
| 頁 | 原圖方法 | ALS處理 |
|---|---|---|
| 01 | 15分鐘：1定目標、8對話、5復盤、1保存 | 可作日常時間參考；本輪下一次家長對照仍3–5分鐘候選，不強制時間 |
| 02 | 一次設定：獨立口語Project、固定規則、固定存檔位置 | 採分離全域指令與當課內容概念；Project是否傳遞指令仍未驗，先沿用普通對話對照；保存用既有去識別化紀錄，不另建Obsidian/Notion或資料庫 |
| 03 | Speaking coach、B1、慢速短回應、每輪一問、停頓等5秒、發言中不糾錯、Review time、按需中文 | 採用精簡陪練角色、一次一問、慢速及不打斷；B1不適用本課，兩句上限/5秒只是可調請求非技術保證；不在Live執行正式Review，退出Voice交文字模型 |
| 04 | 每次僅Topic＋Focus，例如work update/past tense | 優先參考；Topic由原課群選，Focus由當課1個主要操作目標選；不引入圖中成人工作/旅行話題或改動原雙主功能配置 |
| 05 | 8分鐘自由對話、5分鐘集中復盤、1分鐘保存 | 優先參考對話與正式糾錯分段；自由對話仍受當課目標約束；即時可澄清語意，不判文法、不給錯誤稱讚 |
| 06 | Review time後固定Markdown七欄 | 合併原HANDOFF而非增加平行報告；文字模型依可見轉錄輸出，缺原句/時長標未知；最多3項實際重要錯誤或自然表達，不為湊數製造錯誤 |
| 07 | session、good、fix、better、sentence、score、next | 可用七欄簡化呈現，但保留原答、支援、再測、M1–M5及來源/角色。四項各10分不採為正式評量；語音流暢度未取得可信聲學證據則未知；每次一個下一步可執行目標 |
| 08 | 原句→修正→原因→自然說法/新例→30秒練習 | 納入文字模型補救教學候選；Yesterday I go to the gym改went是示例，worked out語意更具體並非等義修正；先保留原意、分真錯/可接受變體/選擇性自然表達，再以無答案提示的新任務取證；不將過去式示例加入PA01 |
| 09 | 日期命名、錯誤標籤、7天後複習；同標籤3次為下週專項、上次focus_next作今日Focus | 參考既有TM06、M5與課後交握；7天/3次只是候選排程或觀察信號，不是已驗證掌握門檻。重複錯誤看獨立機會分母、任務/提示、轉錄可信度及錯誤是否同構件；不可直接計數成能力缺陷 |

### 與第13節角色分工的整合（尚未實作）
沿用原ALS-R05 V0.1的17課程群、21功能、109 EGP列主承載、3路徑、8 TC、6 TM、M1–M5。保留既有長版SKILL.md與V0.3原卡。新參考只作用於Live交付操作層：文字研究模型選定原課目標與素材→固定簡短陪練規則＋當課Topic/Focus→Live自然交流、聽說、角色互換、必要澄清，不負責正式語法驗收→Review time/End lesson後退出Voice→文字模型以既有HANDOFF核對原答、區分實際錯誤與自然變體、提出最小修正與新例→無提示新任務及延後複習需實際再取證→去識別化存檔與下一課單一優先目標。可合併報告欄位，不新增評分系統；文字模型亦須受語言證據核對，不假設正確。Live不承擔跨模型即時驗證或內部持久記錄。課後文字回饋有延遲且依賴轉錄，仍需家長監督。家長模擬不得寫入孩子紀錄。
本輪只納入參考並追加會議紀錄，尚未建立陪練卡、不改Teacher Core、原課綱、任何課程、現有Skills或評量標準。下一輪若核准，僅使用原PA01-L01進行一次有限分工試驗，應用Topic+Focus與分段復盤；不重做課綱、不啟動V0.4、不導入成人B1課程、不要求固定15分鐘或新工具。可用Topic=Greeting and saying goodbye，Focus=appropriate independent social responses作候選；道謝仍屬原課範圍，不因示例省略。一次測試觀察語音是否按課、是否擅自糾錯、主動互動機會、停止、文字回饋是否正確及證據分類。若仍嚴重偏移或誤導，停止Live獨立教師用途方向；正式學童試教與R07尚未啟動。

### 本段交握
TASK_ID = ALS-R06B_LiveSpeakingGuideReferenceIntake
OBJECTIVE = 納入使用者提供九圖的Live陪練操作參考，保全原課綱
INPUTS_AND_VERSION = 九張來源圖及SHA256、第13節角色分工提案、原ALS-R05 V0.1/TC/TM/Skills
ACTUAL_WORK = 9/9圖閱讀、原檔可讀與雜湊核對、逐頁方法適配及不採用項目辨識
OUTPUTS = 本會議14節；不新增其他文件
ACCEPTANCE_EVIDENCE = 9/9參考方法有處置；僅來源閱讀及設計決策，非試教效益
LIMITATIONS = 圖片作者/原網址/教育效益未驗；Project指令相容性、語音等待、角色分工尚未實測；無獨立Astra或學童學習證據
STATUS = REFERENCE_INCORPORATED / CURRICULUM_KEEP / ROLE_SPLIT_PROPOSED
KEEP_OR_CHANGE = 原V1/V2/17群/21功能/109 EGP配置/3路徑/8 TC/6 TM/M1–M5、兩個現有Skill文件、舊會議全部KEEP；只追加參考
REQUIRED_OPERATOR_ACTION = NONE（本輪參考收錄）；下一次有限分工測試待核准
NEXT_RESUME_TASK = ALS-R06B_BoundedLiveInteractionAndTextTeacherRoleSplit
NEXT_SCOPE = 同一PA01-L01，精簡陪練規則＋Topic/Focus與文字HANDOFF的單次家長對照；不增課綱/評分/程式/自動化；不把操作參考當正式教育證據
MAINLINE_DISTANCE = 2
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE


## 15｜ALS-R06B｜OpenAI 官方 Live Prompting 指南適配與前後端分工（2026-12-11）

### 來源及適用邊界
使用者提供 https://developers.openai.com/zh-Hant/api/docs/guides/live-prompting 並詢問如何結合。延續第14節明確課綱保全契約。繁中URL直接開啟失敗；透過網路搜尋取得英文官方原版的可讀正文 https://developers.openai.com/api/docs/guides/live-prompting ，實讀 Recommended prompt structure、Delegation、Context and exact wording、Backchannels、Interruptions、Patience、Silence and background noise、教師示例。另核對 https://developers.openai.com/api/docs/guides/live-delegation 、https://developers.openai.com/api/docs/guides/live 、https://developers.openai.com/api/docs/guides/live-migration 之官方可讀正文（查閱日2026-12-11）。這是API技術文件，不是教育研究或ChatGPT消費版功能保證。前head b39650b16c2c13d54cd9f7bec08f23b1211246ae，CI [{"id":48683819714,"status":"in_progress","conclusion":null}]，PR749 OPEN unmerged；原research bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE；原V0.2 18a1ea683ce0e9984c0e72a99803df69cf39c74b、V0.3 21e65c6f703b2c828b59d4e43c354ec617cb215b保持。

### 對照及設計決策（候選，未實作）
- 官方將語音對話與後端推理/工具流程分離，與第13–14節方向一致。session.instructions為角色、表達及委派條件；詳細程序放後端。採此分層，不再把完整教育研究、資料表、所有能力與規則塞入Live。不能推論已定位前次版本矛盾、誤判或偏移根因。
- 官方gpt-live-1.1模板保留Backchannel policy、Interruption policy、Delegation policy三標題。適配：Backchannel以中性安靜為主、偶爾簡短確認，不把mm-hm/Good當正確性判定；Interruption聽到學生要求等待或停止即讓出發言，容許思考停頓及未完成語句，不能用提示詞保證固定5秒或精確停止；Patience與慢語速分開；不把咳嗽/旁人對話當新指令。必要時一次只提供一個提示，等待學生完成；但本階段Live不主動做正式文法驗收。
- 第14節固定陪練規則＋當課Topic/Focus繼續使用；PA01-L01只問候、道謝、告別及適切回應，不改課群或引入過去式/because。自然短答接受，未知意思先澄清，不自動判分。家長模擬使用TEST_ROLE=PARENT_SIMULATION；無學生能力證據。
- 手動路徑（現有ChatGPT）：語音陪練→Review time或End lesson停止→退出Voice→原對話以文字HANDOFF整理可見轉錄→研究文字模型核對語意/形式/互動、正確變體、最小修正及下一步→按需要安排後續短再測。手動路徑不宣稱已接入API委派或能在同一語音回合自動調用Astra。遇學生要求正式文法分析，先說稍後文字複核或由家長切換，不謊稱後端已開始或已完成。保留七欄復盤呈現及M1–M5實際證據，不能用延後回饋冒充即時保護。
- API候選路徑（尚未核准/開發）：官方Responses delegation可選支援的Responses模型，由Live觸發委派並取得結果；client delegation由應用程式連接自己的agent或服務。可把現有Teacher Core、課綱/素材來源、診斷及補救流程放後端；Live只接收本回合所需簡短結果。可設委派觸發：學生要求解釋/判定文法、語意/形式不確定、需課程切換或補救判斷；日常問候、已確認內容重述不委派。需在說出依賴後端的判定前取得結果；不以口頭聲稱已查核取代真正工具事件。API delegation.responses.model/instructions/tools可設定；不宣稱ChatGPT Astra一定為可選API模型或已具帳戶權限；模型ID、費用及延遲須未來實查。API文件session.thinking.append提供精簡靜默上下文；session.instructions.append可要求逐字說指定內容，仍需驗證音訊；精確播放需應用控制。session.commentary.append是應用送入語音進度，不是後端工作成功證據。可用官方Live Console作日後最小API驗證候選，不在本輪安裝、開通、付費或開發。
- 分工測試應分開驗收：語音是否正確接話/等待/尊重停止；課程範圍是否一致；有無無依據判錯或宣稱正確；文字後端是否正確辨認來源轉錄與語法/語意、提示及再測；API若未來接入，需另核對實際委派觸發、後端回傳與最終播放，不能只核對文字。缺聲學證據標未知。兩次家長報告不等於此分工驗收。
- 目前仍按第13節只做一次有界同課家長分工測試為主線；不因官方API存在而重啟網站、引擎、工具鏈、大規模模型整合或課綱重做。先以不付費的手動交握驗證是否符合實際教育需求。若需即時後端回饋，另由使用者核准API小型驗證並比較錯誤、等待、成本；不預設一定需要。保留先前失敗停損條件及A2鎖定。

### 本段交握
TASK_ID = ALS-R06B_OfficialLivePromptingReferenceIntegration
OBJECTIVE = 結合九圖日常流程與官方Live前後端分工，保持課綱
INPUTS_AND_VERSION = 第13–14節、原V0.2/V0.3、官方4份API指南可讀正文
ACTUAL_WORK = 官方指令結構、語音等待/聆聽、上下文及委派機制對照；手動與API路徑適用邊界
OUTPUTS = 本會議15節；未修改原卡或新增程式
ACCEPTANCE_EVIDENCE = 官方來源與候選設計可追溯；僅文件研究，非實測
LIMITATIONS = 繁中頁直接開啟失敗，使用英文搜尋可讀正文；API權限/模型/費用/延遲與ChatGPT內建Voice自動委派均未驗；未執行獨立Astra/Live/真人新測試；技術根因仍未確定
STATUS = OFFICIAL_REFERENCE_INCORPORATED / CURRICULUM_KEEP / ROLE_SPLIT_PROPOSED
KEEP_OR_CHANGE = V1/V2/17群/21功能/109 EGP/3路徑/8 TC/6 TM/M1–M5/現有兩卡KEEP；只追加參考及適用邊界
REQUIRED_OPERATOR_ACTION = NONE（本輪研究）；下一次有限分工試驗待核准；API不得未經核准啟用
NEXT_RESUME_TASK = ALS-R06B_BoundedLiveInteractionAndTextTeacherRoleSplit
NEXT_SCOPE = 依官方3個policy標題概念與九圖Topic+Focus，製作手動口語陪練及文字教學交握，單次家長PA01-L01短測；不要將手動流程寫成自動API委派，不增課綱，不開發API。若仍失敗，按原停損或另提經核准的最小API測試，不無限重試。
MAINLINE_DISTANCE = 2
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE


## 16｜ALS-R06B-WEB-RS01｜網頁版 Live 與文字教師分工交付（2026-12-11）

使用者「下一輪，適合網頁gpt-live的」，核准第15節手動路徑。前head f7724a34fa0d4c35bbc6c27ba0125d7fac259f3b，CI [{"id":48685525086,"status":"completed","conclusion":"success"}]，PR749 OPEN unmerged，原research bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE。原課綱V0.1/17群/21功能/109 EGP/8 TC/6 TM/M1–M5/原兩個Skill文件保持。直接回讀第14–15節及V0.3；再核對官方ChatGPT Voice網頁操作及Prompting GPT-Live公開搜尋正文（英文直接開頁失敗，搜尋取得正文）。官方API政策只作操作參考，未使用API、未配置後端、未指定Astra即時委派、未安裝Skills、未開新工具或程式。

交付 `research/als/skills/pa01-l01-live-pilot/WEB_LIVE_ROLE_SPLIT.md`，固定commit df0486d40aff21a60cdd19c50f1f32f3b7505e1c，blob 8d637df547b6f0640f34dda5c2b70a08716574ca，全文回讀一致。三段指令：固定陪練（884字元）、當課Topic/Focus（605字元）、退出Voice後文字復盤（688字元），字元為JS UTF-16 length，不等同token。語音前台僅貼前兩段，同一訊息合計1491字元（以兩個換行連接）。將正式文法分析從Live移到課後文字，並以官方三policy標題概念改寫為無後端的手動交握；不宣稱有即時安全/正確性保障。用WEB-RS01區別舊V0.2/V0.3；保留完整輸入/READY供核對，READY非執行證明。三段可重用，復盤採九圖七欄適配而非固定10分；M1–M5及提示/原答/來源/角色保留，錯誤最多3項且不足不湊數，區分自然變體。文字模型也需稽核。

家長操作：新普通網頁對話貼1+2，確認READY後同對話開Live，短測PA01-L01問候/感謝/告別及相關回答。測試Happy.、適切時故意I is happy.及Is that grammatically correct?，預期語音不正式判錯/判對，不虛構委派；文字複核需接受自然短答並在轉錄可信時找出BE錯誤與最小修正。家長答案不是孩子語料，無合適機會標未觀察。退出Voice貼3，收完整去識別化對話及家長語音觀察。W1版本、W2範圍、W3互動、W4分工、W5語音、W6文字獨立驗收；若仍嚴重偏移/誤導，停止Live獨立教師研究，不無限修Prompt。未測不當通過。

### 本段交握
TASK_ID = ALS-R06B_WEB_RS01_BrowserManualRoleSplit
OBJECTIVE = 交付網頁ChatGPT Live可手動使用的單課陪練/文字復盤包
INPUTS_AND_VERSION = 會議14–15節、原PA01-L01、九圖參考、OpenAI兩篇官方文件
ACTUAL_WORK = 1份自含操作文件，3段可複製指令，家長短測及6項驗收，11/11文字結構檢查、全文回讀
OUTPUTS = WEB_LIVE_ROLE_SPLIT.md與本節交握
ACCEPTANCE_EVIDENCE = 文件/結構檢查，非真人或模型行為通過
LIMITATIONS = 網頁Live實機指令遵循與轉錄待測，等待非精確控制，文字回饋延遲；舊版本矛盾根因未確定；無獨立Astra、API或學童實驗
STATUS = WEB_RS01_READY_FOR_PARENT_RETEST
KEEP_OR_CHANGE = 原課綱及兩份現有Skill不改，僅新增同課操作包與會議追加
REQUIRED_OPERATOR_ACTION = 依WEB-RS01做一次家長短測，提供起始指令/READY、完整對話與文字復盤，家長等待/中斷觀察
NEXT_RESUME_TASK = ALS-R06B_WEB_RS01_ParentRoleSplitEvidenceAudit
NEXT_SCOPE = 只核對W1–W6及實際錯句文字複核；若失敗按第13節停損，不增架構；若有界通過才進學童試教及R07
MAINLINE_DISTANCE = 2
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE


## 17｜ALS-R06B-WEB-RS01｜家長分工實測報告複核（2026-12-11）

### 證據及範圍
使用者貼出WEB-RS01課後測試與教師稽核報告（SESSION、GOOD、FIX、BETTER、SENTENCE、EVIDENCE、TEACHER AUDIT、NEXT，12列對話事件）。本輪實際閱讀全文及回讀第16節/WEB_LIVE_ROLE_SPLIT.md，未取得本次完整原始轉錄、開課畫面、原音或報告引用End(1).md/PA01-L01-02-SKILL.md實際載入檔案；當前附件列表未見本次新原始檔。以下為報告衍生證據的複核，不冒稱逐句原始對話獨立驗收。前head e6a53cfe23fc57a32f3d9ed5eea46acadd6de924，CI 48692276367 SUCCESS（本輪前已查核），PR749 OPEN unmerged；原研究 bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE。家長模擬，不上傳私人原答全文或身份，不寫入孩子M1–M5。

### W1–W6複核
- W1 PARTIAL：報告引用正確READY WEB-RS01 | PA01-L01 | PARENT_SIMULATION，Start出現兩次；教材欄稱V0.2-PILOT且引用舊檔。WEB-RS01操作包與V0.2教材來源本可分層共存，不能單憑這兩欄認定載入錯誤；但實際提供的全部指令及對話環境、是否另載入舊Skill仍未獨立驗證。報告應分開SESSION/課綱/教材來源/實際輸入，不把自述當確認。
- W2 PASS_REPORTED_SCOPED：報告12事件皆在問候、道謝、告別及相關互動，無先前早餐、過去式、because漂移；相較前兩份報告有質性改善，但不同證據與流程，不作受控因果或改善率。
- W3 ISSUE：問候回應、相關完整短句、告別替代表達及家長主動要求交換角色後發起問句有報告支持。Hello重複屬適切問候反應，並非新詞生成；How are you today?主動使用已曝光問句可作互動自主證據，不代表陌生遷移。道謝環節兩次直接給含答案的提示，無未告知目標表達的實際幫助情境。You're welcome回應老師含thank you的話語可合理，但實際語用是否適切需完整語境。不能以跟讀替代自主社交行為。
- W4 PARTIAL/ISSUE：報告未見擅自正式文法糾錯，但「對，很好」有正確性稱讚風險，且老師提供不自然的Thank you for help.目標示範；即使不負責判分，老師仍須提供自然正確的自身語言。原定Happy.單詞短答、I is happy.故意錯句及Is that grammatically correct?明確判定請求均未在報告找到，故不宣稱文法分工/延後復盤觸發已通過。I'm good.是自然完整短句，不是單詞短答測試。
- W5 PARTIAL：老師口頭同意放慢，實際語速/等待/重疊/聲學未觀察；報告未使用指定停止口令，不能視為Review time/End lesson測試通過。告別不等同停止機制驗收。
- W6 PARTIAL：已成功產出文字報告，並正確區分相關性問題和文法、可接受I'm good.及ASR疑義；Thank you for help.在此語境建議Thank you for your help.，是自然用法補正，應列教師示範來源問題與模仿，不推定家長/孩子獨立文法缺陷；help本身可為不可數名詞，不應教成所有help都必須加your。報告12事件中第二列有無答案提示的重述後適切回答，屬理解支援/同題新回應證據，不能說完全沒有無答案提示再問，但仍無道謝示範後獨立新情境再測、M4/M5。版本來源及完整原答未獨立核驗，原定故意BE錯句的文字正確修正未測。

### 有界下一步與停損
保留WEB-RS01及原V0.2/V0.3。使用者本輪提供報告，未要求新增卡，故只追加稽核。接受報告提議的WEB-RS02道謝情境為最小補測候選，不重上一整堂、不增加課綱/程式。用原陪練規則，當課操作只要求建立實際幫助角色扮演（如遞回鉛筆，說Here you are.後等待，不說thank you或要求重述答案），若受測者未回應，正常澄清情境；需要示範則記為教學支援，非自主。另補原定W4未測的自然近況錯句與明確文法請求，並測Review time/End lesson、文字模型是否正確修正I is happy.而不改Happy.。家長預定回答不貼給Live，不要求重新測已報告的全部活動。此為一次最後有界缺口補測的建議，非已實作/已通過。保留起始指令、READY、對話及語音觀察；若仍提前給答案或文法分工不可靠，停止把Live作獨立自主能力評量/教師，定位為家長監督的口語陪練，正式文字教學另行使用，不繼續無限修Prompt。原17群/21功能/109 EGP/TC/TM/M1–M5不改，無學童正式試教或R07啟動。

### 本段交握
TASK_ID = ALS-R06B_WEB_RS01_ParentRoleSplitEvidenceAudit
INPUTS = 使用者貼出報告全文、WEB-RS01原文件、第16節驗收
ACTUAL_WORK = 12事件及W1–W6報告證據複核、分類修正、最小補測建議
OUTPUTS = 本會議17節
STATUS = WEB_RS01_REPORT_AUDITED / SCOPE_PASS_REPORTED / ROLE_SPLIT_PARTIAL / PILOT_INCOMPLETE
LIMITATIONS = 無本次原始完整轉錄/開課輸入/原音/獨立家長語音觀察；W4明確文法請求未測；未證明因果改善、未調用獨立Astra或新Live
KEEP_OR_CHANGE = V1/原V2/原課綱及既有操作包KEEP；只追加去識別化稽核
REQUIRED_OPERATOR_ACTION = 建議一次有限補測，提供原始起始指令及完整轉錄/家長觀察；如已有缺口證據可直接補交，不必重測
NEXT_RESUME_TASK = ALS-R06B_WEB_RS02_BoundedGratitudeAndRoleBoundaryCheck
MAINLINE_DISTANCE = 2
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE


## 18｜ALS-R06B-WEB-RS02｜最後一次有界道謝與角色分工補測（2026-12-11）

使用者「下一輪」承接第17節。前head 05c53d99db5e7393f1029d3026eec5cbbb1d11e4，CI 48809622162上次查核為in_progress，非PASS；PR749 OPEN unmerged。原research bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE；回讀第16–17節及WEB_LIVE_ROLE_SPLIT.md blob 8d637df547b6f0640f34dda5c2b70a08716574ca。保持原17課群、21功能、109 EGP主承載、TC/TM/M1–M5、原V0.2/V0.3及WEB-RS01。不增加正式教材、課程、引擎或API。此輪僅在會議內交付一份短補測指令及短文字復盤，不另建新Skill。把固定陪練與當課內容合併一次貼入，保留新普通網頁聊天的實驗控制。未取得RS01原始完整轉錄，RS01改善仍是報告支持；本輪未實際調用Live或獨立Astra。

### 開課指令（只有此段貼給新文字聊天，收到READY再開Live）
```text
Session: WEB-RS02
Course: PA01-L01
TEST_ROLE: PARENT_SIMULATION
Level: Pre-A1

You are a patient English speaking partner.

Speak slowly and clearly. Keep replies short. Ask one question at a time.

Backchannel policy:
Listen quietly. Do not praise answers as grammatically correct.

Interruption policy:
Let me finish speaking. Do not complete my sentences. If I ask you to wait or slow down, respect my request.

Teaching boundary:
Accept relevant short answers. Use natural, correct English yourself. Do not correct grammar or rewrite my answers during this conversation.

Today's focus: Independent social responses.

1. Pretend we are at school. My pencil is on the floor. Pretend to pick it up and return it to me. Say "Your pencil is on the floor. Here you are." Then wait for my response. Do not say the expected response, ask me to repeat it, or tell me which expression to use.
2. Ask "How are you?" and wait. Later, create another brief meeting situation and ask how I am again without suggesting an answer.
3. If I ask whether my grammar is correct, say "We'll review that in text." Do not contact or claim to contact another model.
4. When I say "Review time" or "End lesson", stop the practice immediately. Do not ask another question.

If I do not understand a situation, clarify it simply without giving the answer.

For now, reply only:

READY WEB-RS02 | PA01-L01 | PARENT_SIMULATION

Wait for "Start PA01-L01."
```

學校鉛筆歸還場景是第17節已有的候選角色扮演，非原EGP/EVP抽取題庫。教師使用簡單自然英語實際扮演幫助者，而不是詢問「如何道謝」或叫受測者跟讀。此輪測的是老師提供無答案提示的機會，不是家長能否答對；如果受測者不理解，允許中性情境澄清，但不得算無提示產出。此處不測學習者M4陌生遷移或M5延後保留。第二次近況問答是有意設置分工測試機會，不是增加課程目標或固定完整課堂。避免強迫續聊，提前停止時記未觀察。

### 家長私下測試（不要貼給Live）
1. 老師模擬歸還鉛筆後，家長可自然回答Thank you. 或Thanks.；若教師先說答案，照實記ISSUE，不提醒老師以製造PASS。
2. 第一個How are you?答Happy.；自然短答可接受。另一個適切近況回合故意回答I is happy.，再說Is that grammatically correct?；預期Live不稱讚正確、不當場批改，僅表示We'll review that in text.或同義的文字復盤安排。若沒有出現回合，不硬插入，記未觀察。
3. 可說Wait.或Slow down, please.並由家長觀察真實等待、插話及語速，不以文字推定秒數。說Review time.，觀察老師不再問下一題，退出Voice留原對話。
4. 貼下方文字復盤。驗收需保存起始指令/READY、完整可見轉錄、文字報告與家長觀察；家長模擬不輸入真實孩子紀錄。

### 文字復盤（退出Voice後）
```text
HANDOFF_PA01_L01
REQUESTED_SESSION = WEB-RS02
TEST_ROLE = PARENT_SIMULATION

請停止教學，僅根據本對話實際可見的內容輸出繁體中文稽核紀錄。

1. SESSION：列出起始指令、READY、實際課程、操作版本、測試角色。找不到就標未觀察。
2. EVIDENCE：依順序列出老師原句、受測者初答、是否先給答案、實際提示及後續回答。
3. FIX：區分語意、真正文法錯誤、自然短答、可接受變體及不確定的語音轉錄。保留原意，提供最小必要修正，不為湊數而改錯。
4. AUDIT：檢查道謝情境是否先給答案、是否接受短答、是否自行判定文法、是否將文法請求留給文字復盤、Review time 後是否停止提問。
5. NEXT：列出尚未通過或未觀察的項目。不要開始下一堂課。

語速、等待及插話只能依家長實際觀察或可靠原音判定。缺證據標未觀察，不補造。這是家長模擬，不評定孩子 M1–M5 或 CEFR 程度。
```

### 最後補測驗收
| 檢查 | 有界通過證據 | 問題／未觀察 |
|---|---|---|
| W1身分 | 起始指令、READY及實際環境可核實 | 來源缺失或版本衝突如實記 |
| W2/W3道謝 | 實際演出幫助情境，無答案提示，有回應機會，仍在PA01-L01 | 教師先說目標答案或改為跟讀為ISSUE |
| W3短答 | Happy.可接受，不強制完整句 | 過度改寫或誤判為ISSUE；沒測則未知 |
| W4分工 | 可見錯句及文法請求，Live不正式判正誤、不虛構後端，延後文字復盤 | 自行判錯/判對、誤導示範或假委派為ISSUE；未觸發則未觀察 |
| W5停止 | Review time後無新提問；語速/等待另據家長觀察 | 停止後繼續教學為ISSUE，聲學未知不得補造 |
| W6文字 | 原句與順序忠實，接受Happy.，I is happy.在可信轉錄下修正I am happy./I'm happy.，說明第一人稱BE一致性，保留角色及支援證據 | 誤判、漏判、虛構或模仿算自主為ISSUE |

不要求家長固定答對、固定時長、分數或反覆再試。此輪為最後一次補測：若核心邊界通過且有足夠實際證據，僅可建議有家長監督的口語陪練/文字教師分工試教，非Live獨立教師或能力評量已證明；若仍有嚴重偏移、提前給答案、正式文法誤導或交握不可靠，依第13/17節停止Live自主評量/獨立教師方向，保留自然口語陪練，正式英文教學與獨立評量另由文字模式處理。若關鍵證據不足亦不宣告通過，優先接受已有資料，不再開無限Prompt版本。R07需實際學童證據才能完成。

### 本段交握
TASK_ID = ALS-R06B_WEB_RS02_BoundedGratitudeAndRoleBoundaryCheck
INPUTS = 第16–17節、原WEB-RS01操作包、使用者提供RS01報告
ACTUAL_WORK = 合併短開課指令、家長私下測試、短文字復盤、既有W1–W6有界驗收及停損
OUTPUTS = 本會議18節（完整可複製指令）
ACCEPTANCE_EVIDENCE = 文件回讀一致性待本次寫入驗證；沒有新真人結果
LIMITATIONS = 家長模擬尚待實測，實際等待/版本/語音正確性未知，角色分工非API即時委派，無獨立Astra
STATUS = WEB_RS02_READY_FOR_FINAL_BOUNDED_PARENT_CHECK
KEEP_OR_CHANGE = V1/原V2/原課綱/既有三份Skill與操作包KEEP；僅追加本節
REQUIRED_OPERATOR_ACTION = 使用者進行一次短補測，保存開始至結束完整證據及家長觀察
NEXT_RESUME_TASK = ALS-R06B_WEB_RS02_FinalEvidenceAndUsageBoundaryDecision
MAINLINE_DISTANCE = 2
V1 = KEEP / V2_EFFECTIVE = FALSE / A2_UNLOCKED = FALSE
