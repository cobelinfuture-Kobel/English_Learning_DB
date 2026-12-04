# English Grammar A1｜個人導師 01／02 正式會議紀錄 V1.0

紀錄日期：2026-12-04（Asia/Taipei）。本檔取代 V0.1 的部分來源紀錄；原版本由 Git 歷史保留。僅記錄決策、研究依據、候選、缺陷、實作及驗收，不另立教材 authority 或變更治理契約。

## 0. 原始來源與稽核範圍

| 來源代號 | 檔名 | 頁數 | SHA256 |
| --- | --- | ---: | --- |
| S01 | 個人導師_01.pdf | 144 | 5ac60abd02af87cb6f22d86fea475a03dd55f23190962829a1aa5fb6339d3657 |
| S02 | 個人導師_02.pdf | 23 | c93e47ad9cf9203b7ea268e04626bce9cbdd3e02fed9338cf5da4787105623f3 |

兩份 PDF 全部 167 頁文字層可讀，按頁萃取；PDF 本身為對話匯出，不能證明匯出之外的隱藏／刪除訊息也存在。原始 PDF 保存在專案來源，不提交 GitHub。時間以 PDF 頁首匯出日期與可核實 GitHub 時間為準；不把匯出時間當成每輪會議時間。以下 S01:p23 表示 PDF 01 第23頁。研究結果、歷史工具操作及 QA 數字依對話記載，非本輪重新實驗；對外研究全文未重新查核，PR 狀態另外 live readback。已補足 V0.1 的來源缺口，SOURCE_COVERAGE=ALL_SUPPLIED_PDF_PAGES；不是外部成效驗證。

狀態詞：APPROVED（使用者明確授權）；PROPOSED（AI 提案／下一輪安排）；PILOT（試行候選）；REJECTED/SUPERSEDED（被權威或驗收推翻）；COMMITTED（工作分支）；MERGED/CLOSED（歷史正式合併與相應驗收）；PENDING（待驗）。「下一輪」指續行當前工作，不等同核准所有示例、所有後續提案、人工驗收或發布。

本輪 task：Meeting Register V1.0；scope/allowed files：本 Markdown；forbidden：教材、authority、validator、renderer、PR741、其他單元；generated/private artifacts 不入庫；runtime/promotion impact NONE；stop：來源頁碼與決策狀態明確、GitHub 文件回讀一致；研究驗證及教材發布仍留原任務。維持既有 [Task Expansion Control Policy](../governance/PROJECT_TASK_EXPANSION_CONTROL_POLICY.md)。

## 1. 個人導師_01：教學總綱、研究及教材修訂歷程

### 1.1 原 V0.1 六項識別碼（保留並補來源）

| ID | 事項 | 決策／結果 | 狀態 | 原文 |
| --- | --- | --- | --- | --- |
| PT01-01 | 教學總綱 | 有教育研究依據、CEFR／Cambridge、明確順序及可驗證成果。AI 為導師及研究／開發／診斷輔助者；限制無依據修改，不禁止有依據改進。 | APPROVED，既有專案總綱 | S01:p11,p23–28 |
| PT01-02 | GPT-6.2 常設授權 | 先核准 Unit05 96 題，後明確擴為 Unit01–24。保留 GPT-5.6 歷史；受影響 model pin 逐里程碑遷移，不可冒用舊證據；非自動 admission。 | APPROVED／PR740 MERGED | S01:p100–107,118 |
| PT01-03 | Unit01 Canonical23 | 23個 PF04 位置／18 item IDs／14 distinct 原題幹；PF05 0；移除直接目標冠詞提示而保留語境、選項、scoring、selection。 | COMMITTED | S01:p132–140 |
| PT01-04 | 初次 CI | head c7c1fd006bac47233a9d6209438ca57c12391d99；CI 46834886682 401/401。 | 歷史 PASS，非最新 head | S01:p143–144 |
| PT01-05 | 初次成品檢查 | 23/23 修訂、217/217 不變、12 HTML+12 PDF、240 題、39頁；5份重印、7份原檔，18頁視覺抽查；以原結案 HTML 精確 projection，非正式完整 renderer／人工發布。 | 歷史成品 PASS，正式路徑待驗 | S01:p141–144 |
| PT01-06 | 原始對話補錄 | V0.1 缺 S01 原文的問題，本輪已收到兩份 PDF 並讀取全頁。 | SOURCE GAP RESOLVED（限匯出範圍） | S01:p1–144；S02:p1–23 |

### 1.2 從個人導師到研究導向標準化課程

| ID | 討論／原問題 | 決策、用途及驗收邊界 | 狀態 | 原文 |
| --- | --- | --- | --- | --- |
| PT01-07 | 使用者詢問無限個人導師；要求規劃 Unit01–24 | 診斷→教學→獨立作答→錯因／補救／重測→遷移／延後複習→更新狀態。English Learning DB 為正式知識與教材來源；AI 導師不是另造課程，持久 learner state 仍需串接。產品功能敘述僅為歷史對話，不作當前產品規格。 | 使用者需求／AI 架構提案 | S01:p1–5 |
| PT01-08 | 共同教材組織 | 12項教學功能：Pre-Learning、Vocabulary、Morphology、Chunks、Grammar、Sentence Patterns、Sentence Practice、Reading、Speaking、Listening、Writing、Assessment。沿用 Q01–Q10、Drill、Forms、既有資產，不是12套資料庫。U01 Articles、U02 Regular Plural、U03 Subject Pronouns、U04 Place Prepositions、U05 BE、U24 Present Simple Yes/No；U06–23 正式順序需回讀，禁止猜測。 | PROPOSED／既有 authority KEEP | S01:p6–10 |
| PT01-09 | 使用者指出個人化過多、需有依據；原固定每 Unit 10 Lessons（240課）無充分研究支持 | 取消固定課數；標準化課程先於適性調整，螺旋累積且先備技能控制。允許同難度選題、提示、弱點練習量、複習時間、生活情境；不得任意改核心順序、目標、等級及評量標準。 | 使用者明確要求；固定10課 SUPERSEDED | S01:p7–8,11,19–22 |
| PT01-10 | Four Strands 與四技能容易混淆 | Nation 四軌：Meaning-focused Input、Meaning-focused Output、Language-focused Learning、Fluency Development；整體大致平衡，非每堂精確25%。Reading/Listening/Current360；Spoken360/Writing/互動；Pre-Learning/Pattern360/QB；Drill/重述/重複閱讀口說。skill 標籤、句數、題數均不等同實際教學功能或時間。 | 研究導向採用方案；效果待試教 | S01:p11–13,29–37,67 |
| PT01-11 | Lesson 流程與精熟證據 | 八階段 Retrieval Practice、Meaningful Input、Explicit Instruction、Guided Practice、Independent Production、Communicative Task、Corrective Feedback、Delayed Retrieval，可跨課完成；M1 Recognition、M2 Controlled Production、M3 Independent Production、M4 Transfer、M5 Retention 為專案提案，非 CEFR 五級，需對齊既有 Mastery Gate。 | PROPOSED／不新建分級 authority | S01:p19–22 |
| PT01-12 | AI 主動研究與修改 | 五角色 Researcher／Curriculum Designer／Content Developer／Tutor／Evaluator；E1教育研究、E2官方標準、E3語言學權威、E4教材語料、E5學習證據，非高低排名。六問 Problem、Evidence、Applicability、Modification、Validation、Impact；設計—實施—分析—修訂，證據與 Gate 後入庫。 | 總綱 APPROVED；分類為執行框架提案 | S01:p23–28,105–106 |
| PT01-13 | 教材與評量分離 | 共用語言資產；Instructional Materials 用於講解、短文、對話、口語互動、流暢度及引導；Assessment Materials 用於 QB、Forms、Quiz、獨立與延後測驗。控制產出可限定句型，開放產出須依題意/語法接受合理變體；測試先記無提示答案再回饋。 | PROPOSED；不得把教材當考卷反覆作答 | S01:p32–37,54–56 |
| PT01-14 | 各 Unit 改善方向初評 | U01 冠詞指涉與實物描述（first mention→known reference 是初階常見模式，非無例外規則）；U02 數量/購物/複數；U03 說話者聽話者角色；U04 實際空間/資訊差；U05 主詞+BE+NP/AP/place、肯否、多句及自主表達。原資產 KEEP，U06–24 承接已驗證方法。 | 初評／候選，非全部已驗收 | S01:p13–22,26–28,34–35 |

### 1.3 研究來源登錄（歷史對話來源，非本輪重新驗證）

| ID | 原討論中的來源 | 用途／限制 | 原文 |
| --- | --- | --- | --- |
| R01 | [Nation (2007), The Four Strands](https://doi.org/10.2167/illt039.0) | 課程四軌均衡，不規定每堂精確比例 | S01:p11–12,21,29 |
| R02 | [Spada & Tomita (2010)](https://doi.org/10.1111/j.1467-9922.2010.00562.x) | 明確/隱性文法教學統合分析；對話記載41項研究，支持保留明確講解 | S01:p11,21,29 |
| R03 | [Lyster & Saito (2010)](https://doi.org/10.1017/S0272263109990520) | 口語修正性回饋；歷史記載15研究/827人，逐級提示及自我修正為專案試行 | S01:p11,21,29,47,56 |
| R04 | [Kim & Webb (2022)](https://doi.org/10.1111/lang.12479) | 間隔練習；不把 Day7/14 當唯一研究規定 | S01:p12,21,30,48–49,56 |
| R05 | [IES (2007) Practice Guide](https://ies.ed.gov/ncee/wwc/PracticeGuide/1) | 教學與學習安排；非固定課數證明 | S01:p11,21 |
| R06 | [Council of Europe CEFR Descriptors](https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-descriptors-search) | 能力目標與評量，不是單一教學法 | S01:p12,21,30 |
| R07 | [Cambridge Pre-A1 Starters](https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/starters/preparation/) | 兒童活動與能力參考 | S01:p21,29 |
| R08 | [Cambridge A1 Movers](https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/movers/preparation/) | 圖片、聽力、描述、個人問題及差異比較對標 | S01:p21,29,47,72 |
| R09 | 2023 年 5–12歲 L2 multi-word units 系統性回顧 | 對話記載2233筆搜尋、2研究納入；證據不足以推出大量 Chunks 背誦必然提升口說。完整書目/DOI 尚未在 PDF 明示。 | S01:p29–30 |
| R10 | Kim & Eslami (2026)，兒童任務型教學研究 | 對話記載16研究、12報告正面結果，多集中詞彙；支持簡單生活任務試行，完整書目待核 | S01:p29 |
| R11 | van de Pol, Volman & Beishuizen (2010) 教學鷹架回顧 | Contingency、Fading、Transfer of Responsibility；不等於所有年齡/課程一樣有效。PDF 未明示完整 DOI。 | S01:p70 |
| R12 | EGP、EVP、NGSL/SFI、YLE、KET99／four-skill SRT、RAZ A–W、Global Chunks、既有360 | 語言範圍、語料與教材實例，不代替教學效果研究；遵守 canonical authority | S01:p10,24,26 |
| R13 | Focus on Form、Design-Based Research、Lexical Approach、Formulaic Language、Sentence Combining、Mastery Learning／Formative Assessment | 研究方向／概念，不冒稱已找到特定論文、已證明最有效或已批准實作 | S01:p2,11,25–26 |

R01–08 連結直接取自 S01 第21頁 PDF 超連結（去除追蹤參數）；其餘只記實際可定位的書目，待相關實質修訂時再核原文，不因補會議紀錄新增研究任務。

### 1.4 Unit02 實際教材分析與 Pilot V1

| ID | 發現與執行 | 結果／驗收邊界 | 狀態 | 原文 |
| --- | --- | --- | --- | --- |
| PT01-15 | R01＋R02：Q01/Q06/Q09/Q10 原工作包 | 162核心名詞、3726句、1730 approved QB；16×40=640。Reading256/Writing384，Listening/Speaking0（僅 Forms）；256選擇/384文字輸入；10 families各64（Recognition、Meaning Discrimination、Form Selection、Morphology Construction、Error Detection、Error Correction、Context Gap、U01/U02 Integration、Productive Response、Transfer）。72個不同句子直接綁128個位置（72/3726=1.93%），不能推論未綁資產無價值。 | 歷史量化檢查 | S01:p14,29–34 |
| PT01-16 | 固定答案與假遷移 | PRODUCTIVE_RESPONSE horse 題只接受 I can see two horses.，NORMALIZED_TEXT 不證明接受合理 I have...；TRANSFER boy 題提供 word cue＋指定意思，只證明受控遷移。開放題需語意/文法/任務評分，圖／實物新情境驗證自主溝通；原題可保留。 | 缺陷證據／評分改善提案 | S01:p32–33 |
| PT01-17 | Pilot 課程目標 | KP009 two 先備；KP014 plain -s、KP013 number+plural、KP011 adjective+plural、KP012 number+adjective+plural。僅 PLAIN_S_ONLY，不提前 -es/-ies/-ves/-oes 或 irregular。三課 A One and Many、B Describe and Count、C See Have and Ask；各30分鐘，四軌7/8/8/7分鐘試行，教學與測驗時間分離。重用 Q06 ID；I have/I like/I don't like/Can I have 為新增正式 patterns，I can see 為U01繼承；like/don't like 加入 Lesson C 但未納主要評量。 | PILOT／非唯一課程順序或課時 | S01:p38–54 |
| PT01-18 | 活動與評分 | 實物／圖片辨識、明確詞形教學、數量顏色描述、逐步提示撤除、熟悉物品三輪流暢練習（不加新單字、不為速度犧牲準確）、雙方清單分開資訊差；Can I have... 不擅自新增 Q08 功能；先無提示獨立作答，再以等待→數量提示→錯誤重述→示範→完整重說。 | PILOT | S01:p41–47 |
| PT01-19 | Pilot 評量交付 | Day0前測、Day1–3 A/B/C、Day4後測、Day7/14延後；4套24題，共96；四KP各4+Speaking4+Writing4；先口說寫作，後文法防洩漏。Meaning/Quantity/Morphology/Word Order/Sentence Completeness/Independence/Other Errors，記提示、正確、任務；接受合理不同答案，超單元目標另標。原教材與修訂版相近時間難度比較；單一學生結果不能泛化。 | PILOT，結構 PASS、實際等值／成效未驗 | S01:p48–57 |
| PT01-20 | KP012 資產廣度不足 | 3726句中符合KP012核心NP僅5種：two red/new/old books、two blue/small bags；僅book/bag。96評量中71有Q06完整對應、25重組候選；96/96可追溯、16種KP012片語、16個教案原句；Teacher Guide、Answer Key、assessment_items JSON/CSV、Learning Record、QA；新組合未正式Q06 admitted。QuestionBank不變；Pilot V1交付而非 canonical admission、未試教／人工列印驗收，不再擴增工程。 | PILOT STRUCTURAL QA PASS；admission/learner effect PENDING | S01:p51–58 |

### 1.5 其他單元教材 Gap Audit

| ID | 原文發現 | 改善及邊界 | 狀態 | 原文 |
| --- | --- | --- | --- | --- |
| PT01-21 | Unit01 3805 capability index / 474 bindings | first mention3749、known reference39、relation90（標記重疊）；474 angles：first97、transfer35、known11、known transfer35、reference evidence24、connected12、其他260。不得把低資產標記數推成 the 題不足；舊 metadata defect 4→0 仍需驗實際PDF。 | 歷史量化，後續實際審查見PT01-03/29 | S01:p62–64 |
| PT01-22 | Unit03 七代名詞 | 保留20×40=800及 Layer1/2、Drill、R/W；歷史 you/we/it 覆蓋缺陷，修次數仍非功能覆蓋。I/you/we需角色交換，he/she/it/they需自然指涉；先情境對象再代名詞，避免強制平均。最終 Layer全文尚缺，角色轉換是待查候選。 | DEFERRED／待正式回讀 | S01:p15–17,64–65 |
| PT01-23 | Unit04 空間資訊 | 累積 in/near/on/at；新 inside/under/behind/between；next to/in front of 為支援語言，不能升格目標。Listen/read and locate、describe、place objects、information gap；三套360 KEEP，不新增第四套，缺少才補。 | DEFERRED／待最終教材核對 | S01:p17–18,65–67 |
| PT01-24 | Unit05 實際816題與360 | Current/Spoken/Pattern各360/60頁，共同episode，非1080獨立情境；Practice816/330頁。Grammar400、R&Use240、Writing128（80單句＋48短訊息）、Speaking48、Listening0（僅PDF）；Speaking 48僅3種 prompt（18/18/12），Writing後階仍提供整句。保留Q001–720、Core480、Reader360；僅Q721–816修96，優先於待查U01/U03/U04；使用同一episode輸入/對話/句型/產出，不重做素材。 | 缺陷確認／bounded FullFix | S01:p58–69 |

### 1.6 Unit05 Canonical96：候選失敗、權威修正及正式結案

| ID | 歷史階段 | 決策與證據 | 狀態 | 原文 |
| --- | --- | --- | --- | --- |
| PT01-25 | R1/R2 離線候選 | 48W+48S，五階段12/12/12/6/6各技能；Writing對Current360 48/48，提問字串48/48 unique、retention配對12/12；R2修27題、93 fact cards、七代名詞6/7→7/7，仍需查 she/we/they廣度。四類產出 Guided、Source-based、Fact-supported、Free；中文fact card不等於free，unseen需曝光紀錄、retention需間隔/同提示；共同0–2×4 rubric（Meaning/BE/Polarity-Complement/Organization）為試行，非Cambridge official。不可把句數、唯一性、同模型初審當能力。 | 離線候選，後續部分 SUPERSEDED | S01:p69–83 |
| PT01-26 | R2正式權威比對 FAIL | 正式 main d49ff9b4181589c42f01230f0152f49f56378241；讀Q01/02/03/05/09、FAR3、FAR7、PDF816、closeout。完整1632（Core480＋KET text336＋media336＋dictation480），可執行816 text-first。W episode48/48、S0/48，R2把48 Personal Interview改成45 scene descriptions+3 personal；破壞 ORAL_PERSONAL_INFORMATION_EXCHANGE_AND_EXTENDED_PERSONAL_RESPONSE；Q02 123候選=106 approved+8 review+9 blocked，open blocked A2/ready review；來源存在不等於主動目標核准。FAR3要求GPT-5.6，不可冒填。R2拒絕入庫、原教材保留。 | REJECTED／根因確認 | S01:p83–89 |
| PT01-27 | Canonical96 conformance及Renderer preflight | 恢復96/96 Practice/Episode/Task Family、48/48 personal interview、輸出長度18×1句/18×2句/12×3–4句；W學生cue與教師source_fact分離、Guided/Reduced CUES24，後三階 HIDDEN24但保留原文及Final Version48。Q725、727、739、751、752、758、759、760檢查重複/blocked詞彙/指涉及來源。Renderer原 row.get(source_fact)洩漏；分支7a67057d6644decc3a49727a9e5bdaa320687b45，既有renderer+test兩檔；cue isolation/hidden/fail-closed(8異常)/legacy compatibility。僅結構候選不宣告正式入庫。 | COMMITTED preflight／後續正式review | S01:p89–99 |
| PT01-28 | 正式模型授權及Canonical96內容提交 | 使用者明確 p100 核准GPT-6.2 Unit05，p103 核准全部Unit01–24。PR739 model successor 98abec19b13c；五審 Semantic/Pedagogical/Source Grounding/Scope/Answerability，內容SHA綁定，改內容即舊PASS失效；防未授權、超範圍、身分漂移、缺證據、舊hash、自動入庫或Python編寫。PR740 修改 AGENTS.md 及既有治理；Authorization ID A1FS-V1-U01-U24-GPT62-OPERATOR-20261202。先 e3c4f2ed6840dd0214a2ef5a27e4df0538544caf 60題(12W+48S)，再5111f1c4f26f768134d4210bcf557b89d5c23c93補36W；KET672=96 changed+576 unchanged、identity drift0、48 unique prompts。W保留Final Version和來源，非完全自由寫作；同模型編寫覆核非獨立評分，詞義全量未驗。 | APPROVED／正式提交 | S01:p100–117 |
| PT01-30 | PDF816真實生成、驗收、CI FAIL再FullFix | PR740 merge e2ecbcabb6c19ce74147440dd6b74ecf080a4df4；一次性PDF workflow46822472313，分支commit45e49b5bfa72e670ca73dc9c5bc46c5bb3a48996不合併。學生330頁、教師42頁，816/816各自唯一、hash/blob相符、文字邊界0、13頁視覺抽樣8+5（非372頁人工全查）；提交30ba81564e0d50189d5d69437fd7e1b343f8e3ad。CI46823674555 178PASS/1FAIL，頁數 regex double escape 把330算0，非教材錯；只改test，/Page算、/Pages及/PageLabel不算，PyMuPDF交叉330/42，commit ee41f92f26e7223fb5921d8826ad016bfbffe730。CI46827003649 180/180 PASS。 | 歷史 FAIL 已修；PDF不重生 | S01:p118–128 |
| PT01-31 | Unit05正式結案 | PR739 squash merge d80a68d8dc3155acab96e8f6ec5cb02e815b8f03，96/96、576保留、2PDF、Reader360 KEEP、A2 locked；postmerge CI46831406471 180/180 SUCCESS，文字修訂 CLOSED；原816影音延後維持；不宣告學生學習成效、獨立人工review、真實retention。回Unit01–04後依正式順序延伸。 | MERGED/CLOSED（文字修訂） | S01:p128–132 |
| PT01-29 | Unit01正式審查與Canonical23 root cause | Runtime474 R192/W195/S87 practice-only/L0；12×20=240 R96/W96/S48。Writing96=25重組+14NP+15第二指涉+10改錯+21單句+11雙句，32完整句，符合階段而KEEP。S48按8/16/12/12由完成念出到雙句；末階段是否測同一物指涉待逐題檢查，不強制全部。23/96(23.96%) R直接顯示目標冠詞，R2R1 context restoration重新加回；Form02 Q06 Bedroom/tree不一致保守用 First mention: ___ cat.；遮答案仍不足，全部明示 first mention／first reply，PF05保留必要前文。原D0 manifest人工PENDING與歷史closeout12PASS差異待核，不宣告錯誤；僅印刷路徑，非全面runtime審查。 | COMMITTED／本機成品驗收歷史PASS，最終待驗 | S01:p132–144 |

## 2. 個人導師_02：正式 renderer 與驗收失敗閉環

| ID | 原始要求／歷史步驟 | 決策、結果及證據 | 狀態 | 原文 |
| --- | --- | --- | --- | --- |
| PT02-01 | Review ZIP（S01交握） | 12/12 HTML/PDF、240題、39頁；23/23指定修訂；本機成品用凍結HTML+精確projection，不是fresh selector或完整renderer。V0.1引用的738/738屬歷史comment數字，未重新逐欄獨立核驗，不作新PASS。 | 歷史成品PASS | S01:p141–144；S02:p1 |
| PT02-02 | 使用者指定 Drive 自行查 | 原D0 ZIP、Final474、Full3805、compat replay及語言資產；搜尋檔名未找到R4 ZIP，先判定缺件。後續更正：真正輸入為R4 JSON，不要求獨立ZIP；兩條路原R4或SQLite→R4→U18G。 | SEARCH PARTIAL／後續更正 | S02:p1–4 |
| PT02-03 | 下載解開原D0 | D0 2,402,314 bytes CRC/SHA一致，內含R4 260350B、SQLite3969024B、approved293308B、candidate292847B、reconciliation4128B、manifest16361B、12+12教材。R4 12form/48scene/240，semantic E2E及cross-layer各12/12；SQLite integrity OK、474/240、前後hash同。23/23與selected item、correct_answer/accepted_texts及options一致；217/217 HTML/PDF文字，7PDF byte-identical。不要把歷史R4當新selector proof。 | RECOVERY／COMPARISON PASS | S02:p4–7 |
| PT02-04 | 正式renderer執行 | ChatGPT Git clone DNS blocker；GitHub connector可讀源但未完整執行。Windows ZIP 19檔1.82MB，Git/Python/Chrome-Edge，獨立venv，RUN_WINDOWS.bat，回傳result；原始R4不重建runtime。前置/語法/比較器PASS不代表Windows完成。 | 轉本機；歷史阻礙 | S02:p7–10 |
| PT02-05 | 使用者回傳結果，要求檢查 | U01_Canonical23_ExactHead_Result_20261202_162351_343093.zip；head c7c1fd0、R4/PDF hash、CRLF-normalized manifest一致；exit0、12/12 HTML/PDF、39頁、machine12/12、23/23；真正parity FAIL：214/217、237/240 PDF文字、0/12完整HTML。 | 歷史FAIL | S02:p10–11 |
| PT02-06 | 差異與暫存修復 | F01 Q05/Q10/Q15 extra apple/bed/cat Examples；12 HTML缺last-scene CSS，F01/02最後頁僅Q20、F03 Q19–20，原均Q16–20；F04–12分頁同。暫存移除3例與恢復CSS、LF後12/12HTML；非正式程式/PDF重驗。初步提議直接改R1，後續改用既有wrapper。 | 根因症狀定位；scratch PASS | S02:p11–14 |
| PT02-07 | 更深根因／推翻初步修法 | PR519已具跨題答案提示sanitizer與CSS；舊BAT錯呼bare R1，繞過R2R1→R1B-R1。修入口，不重複造renderer。 | ROOT CAUSE CONFIRMED；初步重寫方案 SUPERSEDED | S02:p14–15 |
| PT02-08 | 正式入口修復 | PR741 head9c5e90dc1abd6cd5079843bd1eb4fea6fcd5dcf4，1commit/2檔/2回歸，--canonical23-accepted-replay限定原R4 SHA，保留database/fresh selector模式；Q05/10/15既有防洩漏、Q20合法Example、12formCSS、23題不變。 | COMMITTED；後續CI403 PASS | S02:p15–17,20 |
| PT02-09 | 新Windows包及最終gate | U01_Canonical23_Windows_Reacceptance_R2R1.zip 19檔；輸入、語法、舊缺陷偵測PASS；manifest provenance與逐頁題號新增gate，不只39頁。新版實際結果未回傳；待CI後執行RUN_WINDOWS.bat，不重複舊BAT。 | PENDING_OPERATOR_RESULT | S02:p16–18 |
| PT02-10 | 使用者要求兩對話會議紀錄 | V0.1 PR742曾僅24條及PARTIAL_SOURCE_COVERAGE；要求教育研究、需求、AI提案、核准、失敗及驗收，分離教材PR。兩個教材ZIP非對話；本輪收到167頁PDF，已補來源，維持同檔/同PR並保留歷史。 | 本輪文件完成；待使用者review | S02:p18–23；本次PDF上傳 |

原始 D0 ZIP SHA256 95a4dc57e78936809103a19f868399e910d26b7709bfcd553cbb78d3d47aae50；R4 bbef3d8aa0960f9c6db370e2f1733377cc04be988bb1977fa6504c8b2fb52db7；Review ZIP 7faf321af0cea0cec91dd257fc0c989910c4a3b454be4cdf750841878bdbc03a。私人資料不提交。

## 3. 跨單元改善登錄（PT-G01–08 原ID保留）

此表不是新全域機器契約。已有使用者總綱/正式治理按原核准執行；其他為已知問題的驗收經驗或候選，須在其單元里程碑依據、scope、回歸、CI驗證後採用。

| ID | 改善原則 | 可量化驗收／狀態 | 原文 |
| --- | --- | --- | --- |
| PT-G01 | 優先保留已驗教材，只修有依據缺陷 | Problem/Evidence/Applicability/Modification/Validation/Impact；原ID與未修訂位置不變；既有總綱 | S01:p23–28,105–106 |
| PT-G02 | 隔離同題目標答案、保留必要語境 | first mention明確，known reference前文，答案與scoring不變；U01限定23 | S01:p137–143 |
| PT-G03 | 防跨題洩漏，保留合法示範 | 既有token sanitizer正負例；不全域移除Example | S02:p11–16 |
| PT-G04 | 完整正式生成入口 | exact head、source hash、wrapper、manifest及成品；不重造renderer | S02:p14–16 |
| PT-G05 | 頁數不等於分頁完整 | 逐頁題號、邊界、視覺樣本、hash；頁數parser正負邊界 | S01:p125–128；S02:p12,16 |
| PT-G06 | CI/機器/語意/實際教材/人工/學習效果分開 | 不以歷史PASS、重印、同模型覆核冒充新selector或獨立評量 | S01:p57,111,123,130,143；S02:p7,10–14 |
| PT-G07 | 搜尋封存包內部，先復用來源 | ZIP inventory、CRC、SHA、manifest；避免重傳/重建 | S02:p1–7 |
| PT-G08 | 累積會議紀錄、包含失敗與修正 | 穩定ID、原文頁、核准/實作/驗收分開，保留歷史 | S02:p18–23；本輪 |
| PT-G09 | 四軌不等於四技能標籤 | 實際活動目的、時間及輸入/輸出/流暢度；不硬設每課25%或10課 | S01:p11–22,30–37 |
| PT-G10 | 題量不等於覆蓋/能力 | KP組合廣度、source binding、不同教學功能及獨立使用；U02 KP012例 | S01:p33,52–57 |
| PT-G11 | 鷹架隨階段撤除 | CUES/HIDDEN、teacher fact/learner cue、Final Version；內容提示非完整答案；保留合法模仿 | S01:p69–74,85–98,113–115 |
| PT-G12 | 開放式產出與控制練習分開 | 接受合理答案，語意/詞形/語序/完整度/提示分列；保留原TaskFamily | S01:p32–33,54–56,73–81 |
| PT-G13 | 遷移與保留需真的測到能力 | Exposure記錄、實際延後間隔、等值條件、先無提示再回饋；四種產出不可混稱free | S01:p37,48–49,80–81,115 |
| PT-G14 | 不因修文法破壞任務目的、來源及詞彙 | Practice/Slot/Episode/TaskFamily、Carrier、原始語境、輸出長度；Personal Interview不替成story；R2反例 | S01:p83–95 |
| PT-G15 | 授權與實際版本審查分離 | GPT-6.2長期授權已合併；五項review、hash綁定、保留歷史、禁止Python保護內容生成及未核准發布 | S01:p100–107 |
| PT-G16 | 教學與評量同源不同用途；AI有依據主動改善 | 可測前後與保留；不因做完卷子/句子宣告精熟，不因提案而建第二系統 | S01:p23–28,34–37,67 |

## 4. GitHub 證據、狀態及交握

- [PR740 常設GPT-6.2授權](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/740) MERGED；[治理第9節](../governance/ENGLISH_GRAMMAR_PROJECT_GOVERNANCE.md)，[AGENTS](../../AGENTS.md)。
- [PR739 Unit05 Canonical96](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/739) MERGED；[PDF產出](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/46822472313)、[失敗CI](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/46823674555)、[修復CI](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/46827003649)、[postmerge](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/46831406471)。
- [PR741 Unit01](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741) OPEN DRAFT NOT_MERGED；[初次CI401](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/46834886682)；[成品證據](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7338596133)、[獨立Review](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7339043743)、[D0復原](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7339233180)、[Windows FAIL](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7339869766)、[R2R1入口修復](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7340187905)。[PR519](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/519)歷史路徑。
- 最新 [CI46846229598](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/46846229598)：S02:p20 已記403 PASS/0 FAIL、101.43s，舊401為歷史head；本輪live PR739/740已合併、741及742仍open draft，741 head9c5e90dc1abd6cd5079843bd1eb4fea6fcd5dcf4。
- [PR742](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/742) 文件專用；V0.1 history 7c57e4a797a8bed16b978604a34a3b414eb96807；本次更新只動本檔，無程式或教材改動。

| Unit | 當前已知狀態（截至來源末尾及PR回讀） |
| --- | --- |
| 01 | Canonical23 內容/歷史Review PASS；新R2R1 CI403 PASS；實際新輸出、最終人工核准及merge未完成。Speaking末段精確度等其餘問題不擴至本輪。 |
| 02 | Evidence-Based Pilot V1已交付結構QA；試教、難度等值、實際成效及正式admission待驗；不把25重組候選視為核准Q06。 |
| 03 | 角色轉換、七代名詞功能、最終Layer1/2待回讀；不能把歷史bug說成當前仍存在。 |
| 04 | 空間理解/資訊交換、三套360現有功能待回讀；不新增第四套。 |
| 05 | Canonical96／PDF816 文字修訂 CLOSED；Reader360/影音延後範圍不動。 |
| 06–24 | 依正式Grammar Authority與先備順序；GPT-6.2常設授權不代表已完成／自動發布。 |

頁碼覆蓋索引：S01 1–10導師/教材初案；11–22研究與重評；23–28總綱；29–38研究/Unit02量化；38–51試教；51–58交付；58–68Gap Audit；69–83 R1/R2；83–95權威拒絕及conformance；96–99 renderer；100–107模型授權；108–117正式內容；118–128真實PDF及CI缺陷；128–131合併結案；132–140 U01審查及修正；141–144成品驗收。S02 1–7資料恢復；7–10本機移交；10–14 FAIL與症狀；14–18入口FullFix；18–23會議紀錄。交界重疊頁是同頁不同對話段落，非重複計數。

ENGLISH_GRAMMAR_STATUS = DOCS_ONLY_CI_NOT_VERIFIED（本文件不涉及執行程式；不借用教材CI作文件CI）
SOURCE_COVERAGE = ALL_SUPPLIED_PDF_PAGES
LEARNER_EFFECTIVENESS = NOT_TESTED
UNIT01_NEW_RENDER_ACCEPTANCE = PENDING
A2_UNLOCKED = FALSE
NEXT_SHORT_STEP = U01_Canonical23_R2R1_ExactHeadResultReadback_Then_FinalAcceptanceAndMerge

會議紀錄的未決僅本檔review及後續追加；不另開大型研究、課綱重建或新教材任務。

## 5. 追加交握｜PT-R01｜2026-12-04｜Personal Tutor Meeting Record & Active Audit V1

- 使用者原需求：「每輪交握都要寫會議紀錄, 是否還需要稽核員的腳色來針對會議記錄來做主動式修正」；AI 提出 Developer/Recorder/Auditor、AUD01–10、權限及七步閉環，使用者回覆「下一輪」核准該有限實作。
- 決策：每個實質工作輪（含失敗、阻塞、唯讀研究）追加交握紀錄；主動比對當前範圍相關歷史與證據；有依據的紀錄錯誤可直接更正並保留修訂軌跡；本輪 blocker 走原 FullFix，不自動改正式課程或發佈。採用既有 AGENTS.md、治理第10節、本目錄，不建立平行平台。GPT-6.2 三個順序角色，同模型非獨立稽核。
- Task scope：僅上述三份 Markdown；禁止教材、renderer、資料庫、authority、機器契約及 PR741 修改；無生成物入庫、無 runtime/promotion impact。Stop：三檔精確回讀、範圍核對、決策與稽核紀錄完整。其他發現依原分類處理。
- 依據：本次對話的明確要求及續跑核准；既有治理第9節、PT01-01/02/12、PT-G01/06/08/15/16；[V1.0 固定歷史基準](https://github.com/cobelinfuture-Kobel/English_Learning_DB/blob/8bcef34725b4374249ee70690cd64426085c0c87/docs/meetings/2026-12-04_PERSONAL_TUTOR_01_02.md)；[PR742](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/742)。V1.0 的57條與13來源保留；PT-R01為新增工作輪ID。
- 本輪主動稽核（範圍：本次治理變更與交握紀錄，不重新驗收教材）：
  - AUD01 PASS：保留標準化/實證總綱。
  - AUD02 PASS：本輪核准範圍與第9節相容；不將過往16項提案全部轉成強制教材契約。
  - AUD03 PASS（治理依據）：引用使用者指示及既有治理；外部教學研究未重新驗證。
  - AUD04 N/A：無教材內容修改。
  - AUD05 N/A：無教學活動或評量修改，不宣告成效。
  - AUD06 PASS：適用Unit01–24的交握流程，教材規則仍需各單元驗證。
  - AUD07 PASS：重用既有三處文件與PR，不另建系統。
  - AUD08 PASS（預定範圍）：限三文件，提交後另做實際 changed-files readback。
  - AUD09 PASS（紀錄邊界）：區分歷史403 CI、未回傳R2R1成品、人工驗收；本輪不宣稱新CI或教材PASS。
  - AUD10 PASS（提交前）：新增唯一PT-R01，舊紀錄原文保留；提交後精確回讀另行證明。
- 自我稽核修正：將上一輪提案的「每輪」定義為每個實質工作輪含阻塞與唯讀，不為同輪進度訊息重複建檔；PASS/FAIL 擴充 BLOCKED/NOT_VERIFIED/N/A，防止把未查核當PASS。屬流程細化，不改使用者原授權。
- 本輪沒有發現需要變更既有核准內容的衝突；教材缺陷未重測（N/A），未新增平行開發或超範圍工作。無需新增研究任務。GitHub 寫入及回讀結果以本次 PR 實際 commit 和交握為準；不預寫未發生的 PASS。
- 既有教材主線：Unit01 新R2R1實際輸出／最終驗收合併未完成。下一步保持 U01_Canonical23_R2R1_ExactHeadResultReadback_Then_FinalAcceptanceAndMerge。治理PR742是否合併另依其實際狀態，不宣告已合併。
