"""Page content for the Metavera site. Plain HTML fragments."""

ICON = {
    "video": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="6" width="13" height="12" rx="2"/><path d="m15.5 10.5 6-3.5v10l-6-3.5"/></svg>',
    "moon": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"/></svg>',
    "nosub": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m5.6 5.6 12.8 12.8"/></svg>',
    "person": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="3.6"/><path d="M4.5 20.5c1.2-3.8 4-5.6 7.5-5.6s6.3 1.8 7.5 5.6"/></svg>',
    "card": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="5.5" width="19" height="13" rx="2"/><path d="M2.5 10h19M6.5 15h4"/></svg>',
    "shop": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 9.5 5 4.5h14l1.5 5"/><path d="M3.5 9.5h17v1a2.8 2.8 0 0 1-5.6 0 2.8 2.8 0 0 1-5.6 0 2.8 2.8 0 0 1-5.8 0Z"/><path d="M5 12.5v7h14v-7M12 14v3.5M10.25 15.75h3.5"/></svg>',
    "letter": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/></svg>',
}

def page(file, key, title, desc, body):
    return {"file": file, "key": key, "title": title, "desc": desc, "body": body}

BOOK = '<a class="btn btn-primary js-book" href="https://metavera.au5.cliniko.com/bookings" target="_blank" rel="noopener">Book now</a>'
REVIEWED = '<p class="reviewed">Written and last reviewed by Dr <span class="placeholder">Your Name</span> (AHPRA <span class="placeholder">MED0000000000</span>), <span class="placeholder">January 2027</span>. General information only. It isn\'t personal medical advice.</p>'
DRAFT_LEGAL = '<p class="draft-note"><strong>Draft for review.</strong> This page needs checking by a health lawyer or Miga\'s practice support team before launch. Bracketed items need your details.</p>'

# ---------------------------------------------------------------- Home
HOME = f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Medical weight management · Video consults</p>
      <h1 style="margin-top:14px">Medical weight management with the <span class="accent">same doctor, every visit.</span></h1>
      <p class="lede">Private, doctor-led care by video, Australia-wide. Pay per appointment with no subscription. Prescriptions go to your own pharmacy, and your GP stays in the loop.</p>
      <div class="hero-actions">{BOOK}<a class="btn btn-ghost" href="#how">How it works</a></div>
      <ul class="badges">
        <li>{ICON["video"]}Video consults Australia-wide</li>
        <li>{ICON["moon"]}Evenings and weekends</li>
        <li>{ICON["nosub"]}No subscription</li>
      </ul>
    </div>
    <aside class="track" aria-label="A typical first 12 weeks">
      <div class="track-title"><h3>Your first 12 weeks</h3><span>Same doctor throughout</span></div>
      <ol>
        <li><span class="dot">Dr</span><span class="when">Week 0</span><span class="what">Initial video consult</span><span class="fee num">$89</span></li>
        <li class="soft"><span class="dot">Dr</span><span class="when">Week 1–2</span><span class="what">Results call if anything needs attention</span><span class="fee">No fee</span></li>
        <li><span class="dot">Dr</span><span class="when">Week 4</span><span class="what">Follow-up</span><span class="fee num">$59</span></li>
        <li><span class="dot">Dr</span><span class="when">Week 8</span><span class="what">Follow-up</span><span class="fee num">$59</span></li>
        <li><span class="dot">Dr</span><span class="when">Week 12</span><span class="what">Follow-up</span><span class="fee num">$59</span></li>
        <li><span class="dot">Dr</span><span class="when">Then</span><span class="what">Review every 3 months</span><span class="fee num">$59</span></li>
      </ol>
      <p class="track-foot">A typical plan. Your schedule depends on your treatment and how you're going.</p>
    </aside>
  </div>
</section>

<section id="how">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">How it works</p><h2>Four steps, all from home</h2></div>
    <ol class="steps">
      <li><span class="n">01</span><h3>Book and pay online</h3><p>Choose an evening or weekend time that suits you and pay the $89 consult fee by card. No referral needed.</p></li>
      <li><span class="n">02</span><h3>Tell us about your health</h3><p>Complete a short, secure health questionnaire before your appointment. Have a recent measured weight ready, from a pharmacy or your GP, or your own scales for a weigh-in on video.</p></li>
      <li><span class="n">03</span><h3>Video consult with your doctor</h3><p>A real-time conversation of 20 to 30 minutes about your health, history and goals. If you need blood tests, you can have them at a collection centre near you.</p></li>
      <li><span class="n">04</span><h3>Your plan and follow-up</h3><p>You'll leave with a clear plan. If a prescription is right for you, an eScript goes to your chosen pharmacy. Follow-ups are by video or phone.</p></li>
    </ol>
  </div>
</section>

<section id="different">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">What's different</p><h2>One doctor, clear fees, connected care</h2></div>
    <div class="diff">
      <div>{ICON["person"]}<div><h3>The same doctor, every time</h3><p>You won't be passed between clinicians. The doctor who assesses you is the doctor who manages your care.</p></div></div>
      <div>{ICON["card"]}<div><h3>Pay per visit, no subscription</h3><p>You pay for each appointment as you have it. There's no membership, contract or monthly charge.</p></div></div>
      <div>{ICON["shop"]}<div><h3>Your own pharmacy</h3><p>Prescriptions are sent as eScripts to the pharmacy you choose. We don't sell or supply medicines.</p></div></div>
      <div>{ICON["letter"]}<div><h3>Your GP kept informed</h3><p>With your consent, we send your usual GP a letter after your assessment, so your care stays connected.</p></div></div>
    </div>
  </div>
</section>

<section id="fees">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Fees</p><h2>Simple, published fees</h2></div>
    <div class="fees-grid">
      <table class="fee-table">
        <thead><tr><th scope="col">Appointment</th><th scope="col" style="text-align:right">Fee</th></tr></thead>
        <tbody>
          <tr><td><strong>Initial consultation</strong><span class="sub">Video, 20 to 30 minutes</span></td><td class="price num">$89</td></tr>
          <tr><td><strong>Follow-up</strong><span class="sub">Video or phone, 15 minutes</span></td><td class="price num">$59</td></tr>
          <tr><td><strong>Results call</strong><span class="sub">Only if something needs attention</span></td><td class="price" style="font-size:1.1rem">No fee</td></tr>
        </tbody>
      </table>
      <ul class="fee-notes">
        <li><strong>Paid by card when you book.</strong> Fees are private. Medicare rebates don't apply, and you don't need a referral.</li>
        <li><strong>Included:</strong> a pathology request and review of your results, eScripts, and a letter to your GP.</li>
        <li><strong>Medicine costs are separate.</strong> Medicines for weight management usually aren't subsidised by the PBS, so you pay the pharmacy directly. We'll talk through likely costs before you decide.</li>
        <li><strong>Cancelling:</strong> please give at least 24 hours' notice. Within 24 hours, or if you miss your appointment, the full fee applies.</li>
        <li><strong>If treatment isn't right for you,</strong> the consult fee still applies, because you've had a full assessment. You'll leave with a plan and options for other support.</li>
      </ul>
    </div>
  </div>
</section>

<section id="suitability">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Is this right for you?</p><h2>Who this service is for</h2><p class="lede">Medical weight management is for adults whose weight is affecting their health, or is likely to.</p></div>
    <div class="suit-grid">
      <div class="panel good">
        <h3>This may suit you if</h3>
        <ul>
          <li>You're 18 or over</li>
          <li>Your BMI is 30 or more, or 27 or more with a weight-related condition such as type 2 diabetes, high blood pressure or sleep apnoea</li>
          <li>You can join a video call from a private space</li>
          <li>You're already having weight-management treatment with another provider and would like ongoing care with one doctor</li>
        </ul>
      </div>
      <div class="panel caution">
        <h3>Please seek other care first if</h3>
        <ul>
          <li>You're under 18. Your GP can help.</li>
          <li>You're pregnant, breastfeeding or trying to conceive</li>
          <li>You have a current eating disorder. Specialist support comes first: the Butterfly National Helpline is <span class="helpline">1800 33 4673</span>.</li>
          <li>You've lost weight without trying, or you're acutely unwell. See your GP, or call 000 in an emergency.</li>
        </ul>
        <p class="help">Had an eating disorder in the past? You may still be suitable. We'll talk it through carefully before any decision.</p>
      </div>
    </div>
    <div class="bmi">
      <form id="bmi-form" novalidate>
        <label for="bmi-weight">Weight (kg)<input id="bmi-weight" name="weight" type="number" inputmode="decimal" min="20" max="400" step="0.1" placeholder="e.g. 92"></label>
        <label for="bmi-height">Height (cm)<input id="bmi-height" name="height" type="number" inputmode="decimal" min="100" max="250" step="0.5" placeholder="e.g. 170"></label>
        <button class="btn btn-primary" type="submit">Calculate my BMI</button>
      </form>
      <div class="bmi-out" aria-live="polite">
        <p class="eyebrow">Your BMI</p>
        <p class="value num" id="bmi-value">–</p>
        <p id="bmi-note">Enter your weight and height. Nothing you type here is stored or sent anywhere.</p>
      </div>
    </div>
  </div>
</section>

<section id="faq">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">FAQ</p><h2>Common questions</h2></div>
    <div class="faq">
      <details><summary>Why don't you name medicines on this website?</summary><div class="answer"><p>Australian law doesn't allow prescription medicines to be advertised to the public, so we can't name them here. In your consult, your doctor will go through all your options, including any medicines, their benefits, risks and costs.</p></div></details>
      <details><summary>How much will medicine cost?</summary><div class="answer"><p>It depends on what's prescribed and where you fill it. Medicines for weight management usually aren't subsidised by the PBS, so you pay the pharmacy directly, and the monthly cost can be significant. We'll go through likely costs before you decide, and you're free to compare prices between pharmacies.</p></div></details>
      <details><summary>Do I need a referral or a Medicare card?</summary><div class="answer"><p>You don't need a referral. Our fees are private, so Medicare rebates don't apply to appointments. If you need blood tests, the pathology provider will tell you about any costs. Many tests are bulk-billed with a Medicare card.</p></div></details>
      <details><summary>What happens if I'm not suitable for treatment?</summary><div class="answer"><p>Sometimes the safest advice is not to start treatment, or to get other support first. If that's the case, we'll explain why and give you a plan, which may include a referral or a letter to your GP. The consult fee still applies, because you've had a full assessment.</p></div></details>
      <details><summary>What happens after my first appointment?</summary><div class="answer"><p>Treatment often starts at the first appointment. Sometimes it's safer to wait for blood test results first, and your doctor will explain which applies to you.</p><p>If your results show anything that needs attention, we'll call you at no charge. Otherwise, we'll go through them at your first follow-up. Follow-ups are usually every 4 weeks while your treatment is being adjusted, then every 3 months.</p></div></details>
      <details><summary>Can I have follow-ups by phone?</summary><div class="answer"><p>Yes, where it's clinically appropriate. Your first appointment is always by video. After that, follow-ups can be by video or phone.</p></div></details>
      <details><summary>Can I use my own pharmacy?</summary><div class="answer"><p>Yes. Prescriptions are sent as an eScript to your phone or email, and you can take it to any pharmacy in Australia.</p></div></details>
      <details><summary>Is my information private?</summary><div class="answer"><p>Your health information is held in secure clinical software and handled under Australian privacy law. This website doesn't collect health information. We only share your information with your GP or other providers with your consent, or where the law requires it. Read our <a href="privacy.html">privacy policy</a>.</p></div></details>
      <details><summary>What if I want to stop treatment?</summary><div class="answer"><p>You can stop at any time. Please talk to us first, because stopping some treatments works best with a plan. We'll update your GP too.</p></div></details>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="cta-band">
      <div><h2>Ready to talk it through?</h2><p>Book a 20 to 30 minute video consult for $89. Appointments are available on evenings and weekends.</p></div>
      {BOOK}
    </div>
  </div>
</section>
"""

# ---------------------------------------------------------------- About
ABOUT = f"""
<div class="wrap">
  <div class="page-head"><p class="eyebrow">About the doctor</p><h1 style="margin-top:12px">Dr <span class="placeholder">Your Name</span></h1><p class="lede">A doctor with a special interest in weight management, offering private video consults Australia-wide.</p></div>
  <div class="about-grid">
    <div>
      <div class="photo">Photo goes here<br>(head and shoulders, plain background)</div>
      <div class="idcard">
        <span><strong>AHPRA registration:</strong> <span class="placeholder">MED0000000000</span></span>
        <span><a href="https://www.ahpra.gov.au/Registration/Registers-of-Practitioners.aspx">Check my registration on the AHPRA register</a></span>
      </div>
    </div>
    <div class="prose" style="padding-bottom:0">
      <p class="draft-note"><strong>Draft for you to personalise.</strong> Rewrite this in your own words. Every claim about training or experience must be accurate and verifiable.</p>
      <p>I started this practice because weight management deserves the same care as any other long-term health condition: an unhurried conversation, a proper assessment, and the same doctor at every visit.</p>
      <h2>How I work</h2>
      <ul>
        <li><strong>You see me every time.</strong> I do your assessment, your follow-ups and any results calls myself.</li>
        <li><strong>I look at the whole picture.</strong> That means your history, other health conditions, sleep, mood and eating patterns, not just a number on the scales.</li>
        <li><strong>I'm honest about options.</strong> Including what treatment can and can't do, the costs, and when it isn't the right choice.</li>
        <li><strong>I work with your GP.</strong> With your consent, I'll keep your usual GP informed so your care stays connected.</li>
      </ul>
      <h2>Background</h2>
      <ul>
        <li>General registration with the Medical Board of Australia (AHPRA)</li>
        <li><span class="placeholder">Add verifiable weight-management training, e.g. SCOPE certification from the World Obesity Federation</span></li>
        <li><span class="placeholder">Optional: other experience you'd like to include</span></li>
      </ul>
      <h2>Appointments</h2>
      <p>I consult by video on evenings and weekends, so appointments fit around work and family. Follow-ups can be by phone where clinically appropriate.</p>
      <div style="margin-top:8px">{BOOK}</div>
    </div>
  </div>
</div>
"""

# ---------------------------------------------------------------- Articles
ARTICLES = [
    ("article-chronic-condition.html", "Weight as a chronic condition", "Why willpower isn't the whole story, and what that means for treatment.", "4 min read", """
<p>Obesity is now recognised by major health organisations as a chronic condition, like high blood pressure or type 2 diabetes. About two in three Australian adults live with overweight or obesity, so if you're reading this, you're far from alone.</p>
<h2>Your body defends its weight</h2>
<p>When you lose weight, your body responds. Hunger hormones rise, the hormones that make you feel full fall, and your body uses slightly less energy than before. These changes can last long after the weight comes off. That's why many people regain weight after a diet, and why it isn't a personal failure when it happens.</p>
<h2>Many factors play a part</h2>
<ul>
  <li><strong>Genes:</strong> they influence appetite, fullness and where the body stores fat.</li>
  <li><strong>Sleep and stress:</strong> short sleep and chronic stress both increase appetite.</li>
  <li><strong>Other conditions and medicines:</strong> some affect weight directly.</li>
  <li><strong>Environment:</strong> work hours, food costs and access to safe places to be active all matter.</li>
</ul>
<h2>What this means for care</h2>
<p>Because it's long-term, weight management works best as ongoing care rather than a one-off fix. That usually means regular follow-up, attention to nutrition, activity, sleep and mood, and, for some people, medical treatment where it's clinically appropriate.</p>
<p>It also means care should be free of judgement. Weight stigma is one of the main reasons people put off seeing a doctor. You deserve the same respect and evidence-based care as for any other health condition.</p>
"""),
    ("article-first-consult.html", "What happens in your first appointment", "A step-by-step guide to your initial video consult, so you know what to expect.", "3 min read", """
<p>Your first appointment is a 20 to 30 minute video consult. Here's what happens, and how to get the most out of it.</p>
<h2>Before the appointment</h2>
<ul>
  <li>Complete the secure health questionnaire sent after booking. It asks about your health history, current medicines, eating patterns and mood.</li>
  <li>Have a recent measured weight ready, from a pharmacy or your GP, or have your own scales nearby for a weigh-in on video.</li>
  <li>Find a private, well-lit spot with a reliable internet connection.</li>
  <li>Have a list of your current medicines and any recent blood test results, if you have them.</li>
</ul>
<h2>During the appointment</h2>
<p>We'll talk about your weight history, what you've tried before, your goals, and any other health conditions. We'll also check for things that would make some treatments unsafe or need a different approach, such as pregnancy plans or a history of an eating disorder.</p>
<p>Then we'll go through your options together, including nutrition, activity, sleep and, where appropriate, medical treatment. You'll have time to ask questions, including about costs.</p>
<h2>After the appointment</h2>
<ul>
  <li><strong>Blood tests:</strong> if you need them, you'll get a request you can take to a collection centre near you.</li>
  <li><strong>Prescriptions:</strong> if a prescription is right for you, it's sent as an eScript to your chosen pharmacy. Sometimes it's safer to wait for test results first.</li>
  <li><strong>Your GP:</strong> with your consent, we'll send your GP a letter summarising the plan.</li>
  <li><strong>Follow-up:</strong> usually in 4 weeks. If your results show anything that needs attention before then, we'll call you.</li>
</ul>
"""),
    ("article-protein-muscle.html", "Protein, muscle and weight loss", "Why keeping muscle matters as you lose weight, and two simple ways to protect it.", "4 min read", """
<p>When you lose weight, some of what you lose is muscle as well as fat. That matters, because muscle supports strength, balance, blood sugar control and energy use, especially as you get older.</p>
<p>The faster weight comes off, the more important it is to protect muscle. Two things help most: enough protein, and regular strength exercise.</p>
<h2>Protein</h2>
<p>Many adults who are losing weight benefit from more protein than usual. A common guide is around 1.0 to 1.2 grams of protein per kilogram of body weight per day, and sometimes more. Your doctor or a dietitian can tailor this to you, particularly if you have kidney disease.</p>
<ul>
  <li>Spread protein across the day rather than saving it for dinner.</li>
  <li>Include a protein source at each meal, such as eggs, Greek yoghurt, fish, chicken, tofu, legumes or lean meat.</li>
  <li>If your appetite is low, start meals with the protein part of your plate.</li>
</ul>
<h2>Strength exercise</h2>
<p>Australia's physical activity guidelines recommend muscle-strengthening activity on at least two days each week. It doesn't have to mean a gym.</p>
<ul>
  <li>Bodyweight exercises such as squats, wall push-ups and step-ups</li>
  <li>Resistance bands at home</li>
  <li>Carrying shopping, gardening or climbing stairs</li>
</ul>
<p>Start gently and build up. If you have joint problems or a heart condition, check with your doctor first. An exercise physiologist can design a safe program.</p>
<div class="callout"><p>At your follow-ups, we look at how you're feeling and functioning, not just your weight, because staying strong matters as much as the number on the scales.</p></div>
"""),
    ("article-gp-involved.html", "Why your GP stays involved", "How we work alongside your regular GP, and why connected care is safer care.", "3 min read", """
<p>We provide focused care for weight management, but your usual GP knows your whole health story. Keeping them involved makes your care safer and more complete.</p>
<h2>What we share, and when</h2>
<ul>
  <li><strong>After your first appointment:</strong> with your consent, we send your GP a letter summarising your assessment and plan.</li>
  <li><strong>When things change:</strong> for example, a new treatment, an important result, or stopping treatment.</li>
  <li><strong>Only with your consent:</strong> unless the law requires otherwise, you decide what's shared.</li>
</ul>
<h2>Why it matters</h2>
<ul>
  <li><strong>Other conditions:</strong> weight changes can affect blood pressure, diabetes and other medicines your GP manages, which may need adjusting.</li>
  <li><strong>Screening and prevention:</strong> your GP looks after things outside weight management, such as cancer screening and vaccinations.</li>
  <li><strong>Support if needed:</strong> if you need care we don't provide, such as a mental health plan or referral to an eating disorder service, your GP is usually the best person to arrange it.</li>
</ul>
<h2>Don't have a regular GP?</h2>
<p>That's common, and you can still book with us. We'd encourage you to find one, because having a usual GP is one of the best things you can do for your long-term health. We're happy to help you think about how to choose one.</p>
"""),
]

ARTICLES_INDEX = """
<div class="wrap">
  <div class="page-head"><p class="eyebrow">Articles</p><h1 style="margin-top:12px">Plain-English health information</h1><p class="lede">Short, evidence-based reads about weight and health. General information only. Your doctor will tailor advice to you.</p></div>
  <div class="article-list">
""" + "\n".join(
    f'<a href="{f}"><span class="meta">{m}</span><h2>{t}</h2><p>{s}</p></a>' for f, t, s, m, _ in ARTICLES
) + """
  </div>
</div>
"""

def article_body(t, s, m, html):
    return f"""
<div class="wrap">
  <div class="page-head"><p class="eyebrow"><a href="articles.html" style="text-decoration:none">Articles</a> · {m}</p><h1 style="margin-top:12px;font-size:clamp(2rem,4.4vw,3rem)">{t}</h1><p class="lede">{s}</p></div>
  <article class="prose">
{html}
{REVIEWED}
<div>{BOOK}</div>
  </article>
</div>
"""

# ---------------------------------------------------------------- Legal
def legal(title, lede, html):
    return f"""
<div class="wrap">
  <div class="page-head"><p class="eyebrow">Policies</p><h1 style="margin-top:12px;font-size:clamp(2rem,4.4vw,3rem)">{title}</h1><p class="lede">{lede}</p></div>
  <div class="prose">
{DRAFT_LEGAL}
{html}
<p class="reviewed">Last updated <span class="placeholder">[date]</span>.</p>
  </div>
</div>
"""

PRIVACY = legal("Privacy policy", "How we collect, use and protect your personal and health information.", """
<p>Metavera (ABN <span class="placeholder">[ABN]</span>) is bound by the <em>Privacy Act 1988</em> (Cth) and the Australian Privacy Principles. Because we see patients across Australia, state and territory health records laws may also apply.</p>
<h2>What we collect</h2>
<ul>
  <li><strong>Through our booking and clinical system (Halaxy):</strong> your name, contact details, date of birth, payment details, Medicare details if you provide them, health questionnaire answers, consult notes, test results, prescriptions and correspondence.</li>
  <li><strong>Through this website:</strong> no health information. We use cookie-free analytics that count page visits without identifying you. We don't use advertising or tracking pixels.</li>
  <li><strong>By email:</strong> anything you choose to send. Please don't email detailed health information, because email isn't fully secure.</li>
</ul>
<h2>How we use it</h2>
<p>To provide and coordinate your care, process payments, send reminders, meet our legal and professional obligations, and improve our service.</p>
<h2>Who we share it with</h2>
<ul>
  <li>Your usual GP and other health providers involved in your care, with your consent</li>
  <li>Pathology providers and pharmacies, to carry out your tests and prescriptions</li>
  <li>Service providers who help us operate, such as our clinical software provider and payment processor, under confidentiality obligations</li>
  <li>Others where the law requires or allows it, for example to prevent a serious threat to someone's life, health or safety</li>
</ul>
<h2>Where it's stored</h2>
<p>Your records are kept in our clinical software. <span class="placeholder">[Confirm with Halaxy where its data is hosted, and state that here.]</span> We keep health records for at least the period required by law.</p>
<h2>Access and correction</h2>
<p>You can ask for a copy of your records, or ask us to correct them, by emailing reception@metavera.com.au or writing to us at 19 Hossack Ave, Coburg North VIC 3058. We'll respond within 30 days.</p>
<h2>Complaints about privacy</h2>
<p>Please contact us first. If you're not satisfied, you can contact the Office of the Australian Information Commissioner at <a href="https://www.oaic.gov.au">oaic.gov.au</a> or on 1300 363 992.</p>
""")

TERMS = legal("Terms of use", "The terms that apply to using this website and booking appointments.", """
<h2>About this website</h2>
<p>Information on this website is general and isn't a substitute for personal medical advice. It doesn't create a doctor–patient relationship. Don't use this website or email for urgent or emergency matters: call 000.</p>
<h2>Appointments and fees</h2>
<ul>
  <li>Fees are shown on our <a href="index.html#fees">fees section</a> and are paid by card when you book. Fees are private, and Medicare rebates don't apply.</li>
  <li>The consult fee applies once an assessment has been provided, including when treatment isn't recommended.</li>
  <li>Medicine, pathology and other provider costs are separate.</li>
  <li>We may update fees. Changes won't affect appointments you've already booked and paid for.</li>
</ul>
<h2>Cancellations and missed appointments</h2>
<p>Please give at least 24 hours' notice to cancel or reschedule, using the link in your confirmation email. If you cancel within 24 hours, or don't attend, the full fee is charged. If we need to cancel, we'll offer another time or a full refund.</p>
<h2>Prescribing</h2>
<p>Prescriptions are issued only after a real-time consult and only where clinically appropriate. Booking an appointment doesn't guarantee a prescription.</p>
<h2>Eligibility</h2>
<p>This service is for adults aged 18 and over who are in Australia at the time of their appointment.</p>
<h2>Refunds</h2>
<p>Refunds are given where an appointment doesn't go ahead because of us, or where required under Australian Consumer Law. <span class="placeholder">[Confirm refund wording with your adviser.]</span></p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of Victoria, Australia.</p>
""")

CONSENT = legal("Telehealth consent", "What to know before your video or phone consult.", """
<p>By booking and attending a telehealth appointment, you agree to the following. You'll also be asked to confirm your consent when you book.</p>
<h2>How telehealth works</h2>
<ul>
  <li>Your first appointment is by real-time video. Follow-ups may be by video or phone where clinically appropriate.</li>
  <li>Your doctor can't physically examine you. If an in-person examination or tests are needed, we'll arrange or recommend them.</li>
  <li>We'll confirm your identity at the start of each appointment.</li>
</ul>
<h2>Your part</h2>
<ul>
  <li>Join from a private place where you can speak freely.</li>
  <li>Give accurate information, including your weight, health history and all medicines you take.</li>
  <li>Tell us if your circumstances change, for example if you become pregnant.</li>
  <li>Please don't record the consult without asking first. We don't record consults.</li>
</ul>
<h2>Limits and risks</h2>
<ul>
  <li>A poor connection may affect the consult. If it fails, we'll call you on the number you gave us.</li>
  <li>If your doctor decides telehealth isn't safe or suitable for you, they'll explain why and recommend other care.</li>
  <li>Telehealth isn't for emergencies. Call 000.</li>
</ul>
<h2>Privacy</h2>
<p>Consults use the secure video system in our clinical software. Your information is handled as described in our <a href="privacy.html">privacy policy</a>.</p>
""")

COMPLAINTS = legal("Feedback and complaints", "We want to hear from you, especially if something didn't go well.", """
<h2>Tell us first</h2>
<p>Most concerns can be resolved quickly by talking to us. Email reception@metavera.com.au with your name, appointment date and what happened. We'll acknowledge your complaint within 2 business days and aim to respond in full within 30 days.</p>
<h2>If you're not satisfied</h2>
<p>You can contact an independent body at any time, including without contacting us first.</p>
<ul>
  <li><strong>Health Complaints Commissioner (Victoria):</strong> <a href="https://hcc.vic.gov.au">hcc.vic.gov.au</a>, 1300 582 113</li>
  <li><strong>Australian Health Practitioner Regulation Agency (AHPRA):</strong> <a href="https://www.ahpra.gov.au">ahpra.gov.au</a>, 1300 419 495</li>
  <li><strong>If you live outside Victoria,</strong> you can also contact the health complaints body in your state or territory.</li>
  <li><strong>Privacy complaints:</strong> Office of the Australian Information Commissioner, <a href="https://www.oaic.gov.au">oaic.gov.au</a></li>
</ul>
""")

PAGES = [
    page("index.html", "home", "Metavera · Medical Weight Management", "Doctor-led weight management by video, Australia-wide. The same doctor every visit, pay per appointment, no subscription.", HOME),
    page("about.html", "about", "About the Doctor · Metavera", "About the doctor at Metavera.", ABOUT),
    page("articles.html", "articles", "Articles · Metavera", "Plain-English articles about weight and health.", ARTICLES_INDEX),
    page("privacy.html", "legal", "Privacy Policy · Metavera", "Privacy policy.", PRIVACY),
    page("terms.html", "legal", "Terms of Use · Metavera", "Terms of use.", TERMS),
    page("telehealth-consent.html", "legal", "Telehealth Consent · Metavera", "Telehealth consent.", CONSENT),
    page("complaints.html", "legal", "Feedback and Complaints · Metavera", "Feedback and complaints.", COMPLAINTS),
] + [page(f, "articles", f"{t} · Metavera", s, article_body(t, s, m, h)) for f, t, s, m, h in ARTICLES]
