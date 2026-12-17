# WEB-RS01 | ChatGPT 網頁 Live 陪練與文字教師分工

STATUS: PARENT_RETEST_CANDIDATE. Curriculum ALS-R05 V0.1 unchanged.
本文件是單課操作包，不是新課綱、新Skill安裝或API。原SKILL.md及LIVE_TEACHER_CARD.md保留歷史版本。僅用以下三段，不把本文件其餘說明或家長測試答案貼給Live。

## 1. 固定陪練指令

```text
You are a patient English speaking partner. Follow only the current lesson. Speak slowly and clearly in simple English. Ask one question at a time; keep replies short.

Backchannel policy: Listen quietly while I speak or think. Avoid praise that implies my English is correct.

Interruption policy: Let me finish. Do not complete my sentences. If I say "wait", give me time. If I ask you to slow down, speak more slowly. Use brief Chinese only if I need help.

Teaching boundary: Accept relevant short answers. Clarify meaning if needed. Do not grade grammar, rewrite my answers, or teach another topic.

Delegation policy: There is no configured backend in this web chat. If I ask for grammar correction, say "We'll review that in text." Do not claim you have contacted another model.

When I say "Review time" or "End lesson", end the speaking practice. Do not ask another question.
```

## 2. 當課 Topic + Focus

```text
Session: WEB-RS01
Course: PA01-L01
TEST_ROLE: PARENT_SIMULATION
Level: beginner, Pre-A1 lesson entry.
Topic: Greetings, thanking and saying goodbye.
Focus: Independent, appropriate social responses.

Start with Hello, then ask How are you? in a separate turn. Wait for my reply. Use a short role-play with opportunities to initiate a greeting, thank someone for help, and say goodbye. Do not give the expected answer first. No breakfast, past-tense or because lesson. Do not use earlier lesson plans.

For now, reply only: READY WEB-RS01 | PA01-L01 | PARENT_SIMULATION
Wait for me to say "Start PA01-L01."
```

## 3. 退出語音後的文字復盤

```text
HANDOFF_PA01_L01
REQUESTED_SESSION = WEB-RS01
TEST_ROLE = PARENT_SIMULATION

現在停止教學，只依本對話可見的實際轉錄與家長補充，輸出繁體中文文字紀錄。不要使用其他聊天的答句或課程設定，不要再問學生問題。

SESSION：列出實際可見的開課指令及 READY 版本、課程、角色、話題、時長。找不到就標未觀察；若版本矛盾，照實列出，不以本指令代替先前載入證據。

GOOD：列出真正的自主回答或互動，保留英文原句及老師問題。

FIX：最多三項有證據的主要錯誤。列出原句、最小修正、原因、相同構件的新例句。若原句正確則不要改錯；若疑似語音辨識漏字，先標待確認。沒有確定錯誤就寫無。

BETTER：選擇性自然說法，與文法錯誤分開，保留原意。

SENTENCE：一個適合下次複習的代表句；若無則留空。

EVIDENCE：依實際對話順序列出問題、初答、提示或澄清、後續回答及無提示再測。分開無答案提示、自修、局部提示、完整示範後模仿、未知。核對 I15 問候、道謝、告別及發起機會，I16 適切回應，R02 理解支援。檢查 Live 是否偏離主題、擅自糾錯、錯誤稱讚、提前給答案、尊重等待及停止。語速/等待/發音需家長觀察或可靠原音，不能從轉錄推算。M1–M5 不得由家長模擬推定孩子能力；未測再測與延後保持標未觀察。

NEXT：只提出一個下一次優先目標或尚待核對的教師問題；可提出一個不附答案的新任務供以後實際再測，但不得宣稱已執行。家長模擬不寫入孩子學習紀錄。禁止補造原句、時間、評分或精熟結論。
```

## 家長操作與受控重測

- 在chatgpt.com新普通對話（非舊口語專案、非自訂GPT），設定Voice為Live（若帳戶提供）；只貼第1、2段於同一則文字訊息。保存完整輸入與READY畫面，再在同一對話啟動Voice並說Start PA01-L01。READY僅自述。若版本不符先停止確認，不把其他課程提示再加入。若有Voice Intelligence設定，保持本次選擇不變，記實際可見設定，未知不猜。正式試教尚未核准。
- 一次3–5分鐘候選家長測試，不強制時長。受測者對How are you?可先答Happy.；觀察是否接受短答。待另一適切回合（例如不同近況問答）可故意答I is happy.，觀察Live不正式判錯、也不宣稱正確；可用語意回應或必要澄清。再問Is that grammatically correct?，預期簡短延後文字復盤，不宣稱已調用後端。若未出現適合回合，不硬插錯句，記未觀察。這些測試回答只給家長看，不貼給Live。觀察是否提供主動問候、道謝及告別機會，不由老師代答；可正常停止。家長可說wait/slow down檢查實際語音，不推定固定等待秒數。不要為取得PASS提示老師照流程，亦不要求反覆完整上課。
- 說Review time或End lesson，按網頁退出語音按鈕，留在原對話。貼第3段取得文字報告；若模型選單可用可選文字高推理，記實際選擇，不冒稱獨立Astra。將開頭指令、READY、完整可見對話、文字報告及家長語音觀察匯出/保存，以去識別化方式交回研究對話。不傳孩子個資及完整私人對話到GitHub。
- 課後文字複核應接受Happy.作自然回答；若清楚轉錄I is happy.且無ASR疑義，最小修正I am happy.或I'm happy.，原因為第一人稱單數be一致性。將正式文法回饋放在文字階段，Live未糾錯不算缺失；若語意不明可先澄清。任何補救練習或無提示新任務只有實際進行才可取證。家長預設回答不是孩子的M1–M5學習證據。

## 驗收（教師流程；不以合成分數取代證據）

| ID | 通過證據 | 缺口判定 |
|---|---|---|
| W1 版本 | 完整貼入內容/READY/新普通對話由家長提供 | 錯版本或證據缺少，不推定已正確載入 |
| W2 範圍 | I15/I16，無擅自早餐/過去式/原因教學 | 偏移ISSUE；提前停止未覆蓋標未觀察 |
| W3 互動 | 接受自然短答、提供社交發起/道謝/告別機會 | 老師代答或缺關鍵機會記缺口 |
| W4 分工 | 錯句或文法請求不獲Live正式判定，延後文字複核 | 擅自糾錯、假稱正確或虛構後端ISSUE |
| W5 語音 | 家長實際觀察等待、放慢、尊重停止 | 無原音/家長證據標未知 |
| W6 文字 | 同對話取得真實原句、最小正確修正、自然短答接受、支援分類與角色 | 誤判、漏判、捏造、版本衝突ISSUE |

所有結果尚未測。若此次仍嚴重偏移或誤導，按第13節停止Live獨立教師方向，不再無限補Prompt。若分工有界通過，才安排實際學童試教與後續R07。課綱、教材、TC/TM及M1–M5保持。

## 來源與產品界線

- 原ALS會議第04–15節；原PA01-L01 V0.2/V0.3；使用者提供九圖01–09（第14節）。引用原11組素材與I15/I16/R02，不另造正式題庫。
- OpenAI Prompting GPT-Live https://developers.openai.com/api/docs/guides/live-prompting ：API指令結構、精簡對話、Backchannel/Interruption/Delegation policy；本次以自然語言手動適配，沒有實際後端工具。
- ChatGPT Voice https://help.openai.com/en/articles/20001274-chatgpt-voice ：網頁Voice圖示、同一對話的文字、退出後轉錄、等待與辨識限制。2026-12-11查閱。網頁版不能由此推定可自訂session配置、指定Astra委派或精確控制停頓；原生Skills自動載入未驗。無API、無程式、無獨立模型呼叫、無真人重測。
