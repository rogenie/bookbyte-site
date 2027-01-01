# All guides. build.py publishes an article only when its "published" date (Pacific time) has arrived.
# Scheduled runs append new article(...) entries to ARTICLES. See _src/PUBLISHING.md.
CTA = "https://computatio.io/?utm_source=bookbyte&amp;utm_medium=referral&amp;utm_campaign="
from urllib.parse import quote
from html import unescape

def share_box(path, h1):
    """Share buttons for an article: LinkedIn, Facebook, X, email, copy link."""
    url = "https://bookbytellc.com" + path
    u = quote(url, safe="")
    t = quote(unescape(h1), safe="")
    links = [
        ("LinkedIn", f"https://www.linkedin.com/sharing/share-offsite/?url={u}"),
        ("Facebook", f"https://www.facebook.com/sharer/sharer.php?u={u}"),
        ("X", f"https://twitter.com/intent/tweet?url={u}&amp;text={t}"),
        ("Email", f"mailto:?subject={t}&amp;body={u}"),
    ]
    a = "".join(f'<a href="{h}"{"" if n == "Email" else " target=\"_blank\" rel=\"noopener\""}>{n}</a>' for n, h in links)
    copy = (f'<button type="button" data-url="{url}" onclick="var b=this;navigator.clipboard.writeText(b.dataset.url)'
            f'.then(function(){{b.textContent=\'Link copied\'}},function(){{prompt(\'Copy this link:\',b.dataset.url)}})">Copy link</button>')
    return f'<div class="share" aria-label="Share this guide"><b>Share this guide:</b> {a}{copy}</div>'

def article(path, hub, hub_name, title, h1, desc, published, intro, sections, cta_html, sources, slug):
    src = "".join(f'<li><a href="{u}">{t}</a></li>' for t,u in sources)
    body = f'''<section class="hero small"><div class="wrap narrow">
<p class="eyebrow"><a href="{hub}" style="color:inherit;text-decoration:none">{hub_name}</a></p>
<h1>{h1}</h1>
<p class="lede">{intro}</p>
<p class="muted" style="color:#bbb">By: Computatio &middot; Last reviewed {published}</p>
</div></section>
<section><div class="wrap narrow prose">
{sections}
<div class="cta"><b>Short on time?</b> {cta_html.replace("CTAURL", CTA+slug)}</div>
{share_box(path, h1)}
<div class="callout"><b>Free download:</b> <a href="https://computatio.io/free-guide/?utm_source=bookbyte&amp;utm_medium=referral&amp;utm_campaign={slug}">47 write-offs for the self-employed</a>, a 42-page guide with the IRS rules behind each deduction. Free when you join the Computatio newsletter.</div>
<h2>Sources</h2><ul>{src}</ul>
<p class="fine">This guide is general information, not financial, tax or legal advice for your situation. We work hard to get it right, but we can make mistakes, and rules change. Check the official sources above before you act.</p>
</div></section>'''
    return {"path":path,"hub":hub,"hub_name":hub_name,"title":title,"h1":h1,"desc":desc,"body":body,
            "article":True,"published":published,"reviewed":published}

ARTICLES = [
article("/bookkeeping/do-your-own-bookkeeping/","/bookkeeping/","Bookkeeping",
 "How to Do Your Own Bookkeeping When You're Self-Employed",
 "How to do your own bookkeeping when you&rsquo;re self-employed",
 "Do your own bookkeeping when you're self-employed: separate accounts, Schedule C categories, monthly reconciling, receipts and tax set-asides.",
 "2026-11-16",
 "You know you should keep books. You just don&rsquo;t know where to start, and the shoebox of receipts keeps growing.",
 '''<div class="callout"><b>Quick answer.</b> To do your own bookkeeping when you&rsquo;re self-employed, keep business money in its own account, sort every transaction into the expense lines on Schedule C, save receipts, reconcile each account to its statement every month, and set aside money for tax. About 15 minutes a week and 30 minutes a month keeps it current.</div>

<h2>You&rsquo;re not sure what &ldquo;doing the books&rdquo; even means</h2>
<p>Most freelancers and owner-operators were never taught bookkeeping. So it stays on the to-do list. Bank transactions pile up, and you tell yourself you&rsquo;ll sort it out before taxes.</p>
<p><b>Bookkeeping is just a record of money in and money out, sorted so you can see your profit.</b> That&rsquo;s it.</p>

<h2>Your business and personal money are tangled</h2>
<p>The second problem is the mix. Coffee, client payments, software and groceries all run through one card. Every transaction becomes a question: was that business?</p>

<h2>What it costs to wait until tax time</h2>
<p>Self-employment tax alone is 15.3% (12.4% Social Security plus 2.9% Medicare), and it applies once your net earnings reach $400. Income tax comes on top. If you don&rsquo;t track profit during the year, that bill arrives as a surprise.</p>
<p>Records matter after you file too. The IRS can generally assess more tax for 3 years after you file. That window is 6 years if you leave out income worth more than 25% of the gross income on your return. Without receipts, a deduction you really earned is hard to defend.</p>

<h2>Picture this instead</h2>
<p>It&rsquo;s the first week of the month. You open one account, see every transaction already sorted, and know your profit to the dollar. You move your tax money aside and close the laptop. In January, your full-year report lines up with your Schedule C, and filing takes an afternoon.</p>

<h2>The one-hour bookkeeping routine for the self-employed</h2>
<ol>
<li><b>Open a separate business account.</b> Use one checking account, and one card if you need it, for business only. You don&rsquo;t need an LLC; a second account used only for business works. If your money is already mixed, pick a start date and separate from there. See <a href="/ai-accounting/separate-business-personal-expenses-ai/">how to separate business and personal expenses with AI</a>.</li>
<li><b>Pick one place for your books.</b> A spreadsheet works for a few dozen transactions a month. Past that, software that imports bank transactions saves time. What matters most is one system, kept current.</li>
<li><b>Use Schedule C lines as your categories.</b> Sole proprietors report on Schedule C, and so do most single-member LLCs unless they chose to be taxed as a corporation. Use its expense lines, such as car and truck expenses, contract labor, insurance, office expenses, supplies, travel, meals and utilities. Add two non-expense categories: <b>owner draws</b> (money you take out) and <b>owner contributions</b> (personal money you put in). Our <a href="/ai-accounting/chart-of-accounts-with-ai/">chart of accounts guide</a> has a template.</li>
<li><b>Categorize every week.</b> Fifteen minutes. Add a short note to anything unusual, because you won&rsquo;t remember in April.</li>
<li><b>Save receipts and documents.</b> Phone photos of receipts, invoices, 1099s and statements, in one folder per year. If you have employees, keep employment tax records at least 4 years.</li>
<li><b>Reconcile each account monthly.</b> Compare your books&rsquo; ending balance with the bank or card statement. If they differ, look for missing, duplicate or mistyped entries. <b>A month that reconciles is a month you can trust.</b></li>
<li><b>Check profit and set aside tax.</b> Income minus expenses, every month. Move a fixed share of each payment into savings for estimated taxes. See our <a href="/estimated-taxes/quarterly-estimated-taxes-california/">guide to quarterly estimated taxes</a>.</li>
<li><b>Close the year in January.</b> Reconcile December, clear any uncategorized items, and list contractors you paid. For payments made in 2026, you generally file Form 1099-NEC for a contractor you paid $2,000 or more (it was $600 for earlier years).</li>
</ol>

<div class="callout"><b>State note.</b> In California, if you sell or lease taxable physical products, you generally need a free seller&rsquo;s permit from the California Department of Tax and Fee Administration (CDTFA). Sales tax you collect isn&rsquo;t your income, so track it separately.</div>

<h2>Let AI do the weekly sorting</h2>
<p>You don&rsquo;t have to be technical. Export last week&rsquo;s transactions as a spreadsheet and paste them into any AI chat tool with this prompt:</p>
<div class="callout"><b>Prompt.</b> &ldquo;I&rsquo;m a self-employed [your work]. Sort these transactions into Schedule C expense categories, plus Owner draw, Owner contribution and Income. Return a table with date, description, amount, category and a confidence of high or low. Mark anything that could be personal as low.&rdquo;</div>
<p><b>Example (made-up data):</b></p>
<table>
<tr><th>Date</th><th>Description</th><th>Amount</th><th>Category</th><th>Confidence</th></tr>
<tr><td>Nov 3</td><td>Adobe subscription</td><td>-$59.99</td><td>Office expenses</td><td>High</td></tr>
<tr><td>Nov 4</td><td>Client payment, Lane Studio</td><td>$1,800.00</td><td>Income</td><td>High</td></tr>
<tr><td>Nov 5</td><td>Transfer to personal checking</td><td>-$1,000.00</td><td>Owner draw</td><td>High</td></tr>
<tr><td>Nov 6</td><td>Costco</td><td>-$142.18</td><td>Supplies</td><td>Low</td></tr>
</table>
<p><b>Check the output before you save it.</b> Open every low-confidence line and decide yourself; the Costco run could be groceries. Make sure the table&rsquo;s total matches your bank&rsquo;s total for the week. Remove account numbers before you paste, and read <a href="/ai-accounting/financial-data-safety-ai/">how to keep your financial data safe when you use AI</a>. AI sorts; you still reconcile, keep receipts and own your return.</p>

<h2>How much time does it take?</h2>
<ul>
<li><b>Weekly (15 minutes):</b> categorize and save receipts.</li>
<li><b>Monthly (30 minutes):</b> reconcile, review profit, move tax money.</li>
<li><b>Quarterly:</b> pay estimated taxes.</li>
<li><b>Yearly:</b> close the books, send 1099s, file.</li>
</ul>
<p>If your books are already behind, start with <a href="/ai-accounting/catch-up-bookkeeping-with-ai/">how to catch up on months of bookkeeping with AI</a>. Or hand the routine off entirely.</p>''',
 'If your books are already behind, or you&rsquo;d rather not spend the hour, <a href="CTAURL">Computatio</a> keeps your books current for $500 a month, with an accountant reviewing every account.',
 [("IRS: Topic no. 305, Recordkeeping","https://www.irs.gov/taxtopics/tc305"),
  ("IRS: Instructions for Schedule C (Form 1040)","https://www.irs.gov/instructions/i1040sc"),
  ("IRS: Self-employment tax (Social Security and Medicare taxes)","https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes"),
  ("IRS: Am I required to file a Form 1099 or other information return?","https://www.irs.gov/businesses/small-businesses-self-employed/am-i-required-to-file-a-form-1099-or-other-information-return"),
  ("CDTFA: Obtaining a seller's permit","https://cdtfa.ca.gov/taxes-and-fees/faqseller.htm")],
 "do-your-own-bookkeeping"),

article("/estimated-taxes/quarterly-estimated-taxes-california/","/estimated-taxes/","Estimated taxes",
 "Quarterly Estimated Taxes in California: 2026 Guide",
 "Quarterly estimated taxes in California: a 2026 guide",
 "Who must pay California estimated tax, IRS and FTB due dates for 2026, the 30/40/0/30 schedule and safe harbor rules, with a worked example.",
 "2026-10-23",
 "You&rsquo;re self-employed in California. Nobody withholds tax from your income, so you&rsquo;re supposed to pay it yourself during the year. But how much? When? And to whom: the IRS, the state, or both?",
 '''<div class="callout"><b>Quick answer:</b> if you expect to owe at least <b>$1,000</b> to the IRS or <b>$500</b> to California for 2026, you generally must pay estimated tax. The IRS takes four equal payments (April 15, June 15, September 15, January 15, 2027). California takes <b>30% in April, 40% in June, nothing in September and 30% in January</b>. Paying 100% of last year&rsquo;s tax on time (110% if last year&rsquo;s AGI was over $150,000) avoids the underpayment penalty.</div>

<h2>Two tax agencies, two different schedules</h2>
<p>Here&rsquo;s the first problem. The IRS and California&rsquo;s Franchise Tax Board (FTB) both want estimated payments, but not on the same plan.</p>
<table class="tbl"><tr><th>Payment</th><th>IRS</th><th>California (FTB)</th></tr>
<tr><td>1</td><td>April 15, 2026: 25%</td><td>April 15, 2026: 30%</td></tr>
<tr><td>2</td><td>June 15, 2026: 25%</td><td>June 15, 2026: 40%</td></tr>
<tr><td>3</td><td>September 15, 2026: 25%</td><td>September 15, 2026: 0%</td></tr>
<tr><td>4</td><td>January 15, 2027: 25%</td><td>January 15, 2027: 30%</td></tr></table>
<p><b>California wants 70% of the year&rsquo;s estimate by June 15, and nothing in September.</b> If you pay the state on the IRS schedule, you fall behind by June.</p>

<h2>And you don&rsquo;t know how much to pay</h2>
<p>The second problem: your income moves. A big client in March, a slow summer. You can&rsquo;t know this year&rsquo;s tax until the year is over, so any number feels like a guess.</p>
<p>The federal amount isn&rsquo;t just income tax, either. It also covers self-employment tax: <b>15.3%</b> (12.4% Social Security and 2.9% Medicare) on 92.35% of your net earnings. The Social Security part applies only up to the 2026 wage base of $184,500.</p>

<h2>What it costs to guess wrong</h2>
<ul>
<li><b>The penalty grows every day.</b> The federal underpayment penalty is figured separately for each due date, on the amount that was short and the number of days it stayed unpaid.</li>
<li><b>Catching up late doesn&rsquo;t erase it.</b> A later payment is applied first to the earliest unpaid installment, so a short April payment keeps costing you until it&rsquo;s covered.</li>
<li><b>The cash isn&rsquo;t there.</b> Guess low all year and you face one large bill in April, on top of the first payment for the new year.</li>
</ul>

<h2>Picture this instead</h2>
<p>Four dates on your calendar. A tax savings account that already holds the money when each one arrives. Payments sized by a rule, not a guess. <b>No underpayment penalty, even in a year your income jumps.</b> That&rsquo;s what the method below sets up.</p>

<h2>How much estimated tax to pay in California: the last-year method</h2>
<p>The safe harbor rules give you a way to pay without predicting the future. You avoid the underpayment penalty if your payments (plus any withholding) cover the smaller of:</p>
<ul>
<li>90% of this year&rsquo;s tax, or</li>
<li>100% of last year&rsquo;s tax, or 110% if last year&rsquo;s adjusted gross income was over $150,000 ($75,000 if married filing separately).</li>
</ul>
<p>California uses the same 90% / 100% / 110% tests, with one addition: if your California adjusted gross income this year is $1,000,000 or more ($500,000 if married or RDP filing separately), you must base payments on 90% of this year&rsquo;s tax.</p>
<p><b>California&rsquo;s threshold is lower:</b> you generally must pay if you expect to owe at least $500 ($250 if married or RDP filing separately). For the IRS it&rsquo;s $1,000.</p>

<h3>Step by step</h3>
<ol>
<li><b>Find last year&rsquo;s total tax</b> on your 2025 federal and California returns.</li>
<li><b>Multiply</b> by 100%, or 110% if your 2025 AGI was over $150,000.</li>
<li><b>Split it:</b> four equal payments for the IRS; 30/40/0/30 for California.</li>
<li><b>Put all four dates on your calendar</b> now.</li>
<li><b>Open a separate savings account for taxes</b> and move a fixed share of every client payment into it. Pick the share from last year&rsquo;s total tax divided by last year&rsquo;s income.</li>
<li><b>Once a month, <a href="/bookkeeping/do-your-own-bookkeeping/">update and reconcile your books</a></b> so you can see if this year is running far above last year.</li>
<li><b>Pay on time.</b> IRS Direct Pay or EFTPS for the IRS; FTB Web Pay for California, which lets you schedule a payment up to a year ahead. Paper payments use Form 540-ES vouchers. Keep every confirmation number.</li>
</ol>

<div class="callout"><b>Example (made-up data).</b> Ana is a freelance designer in San Diego. Her 2025 AGI was under $150,000, and her 2025 returns showed $12,000 total federal tax and $3,000 California tax.<br>
<b>Federal:</b> 100% of $12,000 = four payments of $3,000.<br>
<b>California:</b> 100% of $3,000 on the 30/40/0/30 schedule = $900 on April 15, $1,200 on June 15, nothing on September 15, $900 on January 15, 2027.<br>
If Ana earns much more in 2026, she&rsquo;ll owe the difference when she files, but no underpayment penalty.</div>

<div class="callout"><b>Next payment:</b> the fourth 2026 payment for both the IRS and California is due January 15, 2027. For the IRS only, you can skip it if you file your 2026 return by February 1, 2027 and pay the full balance with it.</div>

<h2>What if I miss a California or IRS estimated payment?</h2>
<p>Pay as soon as you can. Because the penalty is figured by the day, a late payment usually costs less than no payment. If most of your income came late in the year, the annualized income method on Form 2210 may lower or remove the federal penalty.</p>

<h2>What if my estimated payments keep growing?</h2>
<p>If your profit keeps climbing, look at how your business is set up. Some owners compare an S corporation with staying a sole proprietor. See <a href="/business-structure/s-corp-vs-sole-proprietor-california/">S-corp vs. sole proprietor</a>, or check your projection with <a href="/ai-accounting/estimate-quarterly-taxes-with-ai/">AI and a line-by-line math check</a>. More in our <a href="/estimated-taxes/">estimated tax guides</a>.</p>
<p>Or hand the whole thing off:</p>''',
 'Want your estimates figured for you before every deadline? <a href="CTAURL">Computatio</a> Monthly Books keeps your books current and includes a quarterly estimate check, so you know what to pay the IRS and California each time. $500 a month.',
 [("IRS: 2026 Form 1040-ES, Estimated Tax for Individuals","https://www.irs.gov/pub/irs-pdf/f1040es.pdf"),
  ("FTB: 2026 Instructions for Form 540-ES","https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.html"),
  ("IRS: Self-employment tax (Social Security and Medicare taxes)","https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes"),
  ("SSA: Contribution and benefit base","https://www.ssa.gov/oact/cola/cbb.html"),
  ("IRS: Instructions for Form 2210","https://www.irs.gov/instructions/i2210")],
 "quarterly-estimated-taxes-california"),

article("/business-structure/s-corp-vs-sole-proprietor-california/","/business-structure/","Business structure",
 "S Corp vs Sole Proprietor in California: When to Switch",
 "S-corp vs. sole proprietor in California: when the switch pays off",
 "S-corp vs. sole proprietor in California: how an S-corp can cut self-employment tax, what it costs (1.5%, $800 minimum, payroll) and your break-even.",
 "2026-11-02",
 "Your profit went up, and so did the self-employment tax bill. Someone told you to &ldquo;just become an S-corp.&rdquo; Before you do, here is what changes, what it costs in California, and how to find your own break-even.",
 '''<div class="callout"><b>Quick answer:</b> as a sole proprietor, you pay <b>15.3% self-employment tax on 92.35% of your net profit</b>. As an S-corp owner, you pay Social Security and Medicare tax only on the <b>reasonable salary</b> you pay yourself, not on the rest of the profit. In California, an S-corp also owes <b>1.5% of its net income, with an $800 yearly minimum</b>, plus payroll and an extra tax return. The switch tends to pay off only when your profit is well above a fair salary for your work.</div>

<h2>Self-employment tax takes a big bite</h2>
<p>As a sole proprietor (or a single-member LLC taxed the default way), you pay self-employment tax on your profit. The rate is 15.3%: 12.4% for Social Security and 2.9% for Medicare. It applies to 92.35% of your net earnings.</p>
<p>The Social Security part stops at a yearly cap, $184,500 for 2026. Medicare has no cap. <b>Below the cap, almost every extra dollar of profit carries this tax, on top of income tax.</b></p>

<h2>S-corp vs. sole proprietor in California: the advice conflicts</h2>
<p>One person says an S-corp is a must. Another says it&rsquo;s a trap. Both can be right, because the answer depends on your numbers.</p>
<p>Here is the difference. In an S-corp, you&rsquo;re an employee of your own company. You pay yourself a salary through payroll, and Social Security and Medicare taxes apply to that salary. Profit you take out beyond the salary, as distributions, isn&rsquo;t subject to those taxes. <b>That gap is the whole reason people switch.</b></p>
<p>Outside California, the federal side works the same way, but state taxes and fees differ. Check your own state&rsquo;s rules.</p>

<h2>What an S-corp costs you in California</h2>
<ul>
<li><b>California S-corp tax:</b> 1.5% of the company&rsquo;s California net income, with an $800 minimum each year, even in a loss year.</li>
<li><b>Payroll:</b> you run payroll for yourself, withhold and pay payroll taxes, and file payroll reports. California requires you to register with the Employment Development Department (EDD) within 15 days of paying more than $100 in wages in a quarter. Most owners pay a payroll service.</li>
<li><b>An extra tax return:</b> federal Form 1120-S and California Form 100S each year, usually prepared for a fee.</li>
<li><b>Clean books:</b> an S-corp needs reconciled books and no mixing of personal and business money. See <a href="/ai-accounting/ai-bank-reconciliation/">how to reconcile your bank account</a>.</li>
</ul>
<div class="callout"><b>State note.</b> California waives the $800 minimum for a newly formed S corporation&rsquo;s first tax year, but first-year income is still taxed at 1.5%. California LLCs owe their own $800 annual tax starting in the first year; the temporary first-year exemption ended with tax years starting before 2024. If you plan to form an LLC and elect S-corp status, confirm with the Franchise Tax Board which rules apply to you.</div>

<h2>The salary rule can undo the plan</h2>
<p>The IRS says an S-corp must pay an owner who works in the business reasonable pay for that work before taking distributions. If the salary is too low, the IRS can treat distributions as wages and charge employment taxes on them.</p>
<p>The IRS looks at things like your training, your duties, the time you put in, and what similar businesses pay for similar work. <b>A fair test: what would you have to pay someone else to do your job?</b> If most of your profit comes from your own work, most of it may need to be salary, and the gap shrinks.</p>

<h2>Picture this instead</h2>
<p>You know your break-even number. You know the salary you&rsquo;d pay yourself and why it&rsquo;s defensible. You can see, line by line, what the S-corp would cost in fees, tax and time. You decide once, with your own figures, and stop second-guessing every time someone mentions it.</p>

<h2>When does an S-corp pay off? The break-even method</h2>
<p>You can do this with a calculator or any AI chat tool. You don&rsquo;t need to be technical. Use your real numbers from your books, not a guess.</p>
<ol>
<li><b>Get your net profit.</b> Use last year&rsquo;s Schedule C profit or a 12-month total from your books. If your books are behind, catch them up first; see <a href="/ai-accounting/how-to-use-ai-for-bookkeeping/">how to use AI for bookkeeping</a>.</li>
<li><b>Pick a reasonable salary.</b> Write down what it would cost to hire someone to do your work, and why.</li>
<li><b>Get quotes</b> for a payroll service and for the extra business return.</li>
<li><b>Run the comparison</b> with the prompt below.</li>
<li><b>Check the math yourself</b> with the formulas in the example.</li>
</ol>
<div class="callout"><b>Prompt to copy:</b> &ldquo;Compare two setups for a California business. Net profit: [amount]. Setup A, sole proprietor: self-employment tax = 15.3% &times; 92.35% &times; net profit. Setup B, S-corp: payroll tax = 15.3% &times; salary of [amount]; California S-corp tax = the greater of $800 or 1.5% of (net profit &minus; salary &minus; 7.65% of salary); plus payroll service [amount] and tax return fee [amount]. Show each line with its formula, then the difference. Don&rsquo;t estimate income tax or add any other taxes. List anything you assumed.&rdquo;</div>

<h3>Example (made-up data)</h3>
<p>Jordan is a made-up consultant with $100,000 of net profit. He would pay himself a $55,000 salary as an S-corp.</p>
<table class="tbl"><tr><th></th><th>Sole proprietor</th><th>S-corp</th></tr>
<tr><td>Self-employment or payroll tax</td><td>About $14,130 (15.3% &times; 92.35% &times; $100,000)</td><td>About $8,415 (15.3% &times; $55,000)</td></tr>
<tr><td>California S-corp tax</td><td>None</td><td>$800 (1.5% of about $40,800 is about $612, below the minimum)</td></tr>
<tr><td>Payroll service and extra return</td><td>None</td><td>Get quotes</td></tr></table>
<p>Before fees, the S-corp column is about $4,900 lower ($14,130 &minus; $8,415 &minus; $800). <b>Payroll fees, the business return, California payroll taxes and your time all come out of that.</b> The example also skips income tax effects, such as the deduction for half of self-employment tax and the qualified business income deduction, which can change the result.</p>

<h3>How to check the AI&rsquo;s answer</h3>
<ul>
<li>Redo each line with a calculator using the formulas above. AI tools still slip on arithmetic.</li>
<li>Make sure it used your salary, not a lower number it picked.</li>
<li>Delete any tax it added that you didn&rsquo;t ask for, and any it left out that applies to you.</li>
</ul>
<p><b>Limits:</b> this is a first screen, not a tax plan. It doesn&rsquo;t cover income tax, retirement contributions, health insurance or other states. If profit is modest or swings a lot, the fixed costs usually eat the gap. Keep paying <a href="/estimated-taxes/quarterly-estimated-taxes-california/">quarterly estimated taxes</a> on time either way; more in our <a href="/estimated-taxes/">estimated tax guides</a>.</p>

<h2>How to switch to an S-corp in California</h2>
<ol>
<li>Form a corporation or LLC with the California Secretary of State, if you haven&rsquo;t already.</li>
<li>File IRS Form 2553 to elect S-corp status. To count for a tax year, file it no more than 2 months and 15 days after that year begins (or any time in the year before). The IRS has relief for late elections in some cases.</li>
<li>Register with the EDD as an employer and set up payroll.</li>
<li>Open a business bank account and keep the books separate from day one. Our <a href="/bookkeeping/do-your-own-bookkeeping/">bookkeeping routine for the self-employed</a> shows how.</li>
</ol>
<p>If you&rsquo;d rather not run these numbers alone, the box below is the shortcut.</p>''',
 'Thinking about an S-corp? <a href="CTAURL">Book a free 20-minute call with Computatio</a> to go through your own numbers. Owner-operator returns are quoted on the call.',
 [("FTB: S corporations","https://www.ftb.ca.gov/file/business/types/corporations/s-corporations.html"),
  ("FTB: Limited liability company","https://www.ftb.ca.gov/file/business/types/limited-liability-company/index.html"),
  ("IRS: S corporation compensation and medical insurance issues","https://www.irs.gov/businesses/small-businesses-self-employed/s-corporation-compensation-and-medical-insurance-issues"),
  ("IRS: Instructions for Form 2553","https://www.irs.gov/instructions/i2553"),
  ("IRS: Topic no. 554, Self-employment tax","https://www.irs.gov/taxtopics/tc554")],
 "s-corp-vs-sole-proprietor-california"),
article("/ai-accounting/how-to-use-ai-for-bookkeeping/","/ai-accounting/","AI for Accounting",
 "How to Use AI for Bookkeeping and Keep Your Books Accurate",
 "How to use AI for bookkeeping, and keep your books accurate",
 "Use AI for bookkeeping without wrong numbers: a 3-pass method to categorize transactions, read receipts and close the month, with a prompt to copy.",
 "2026-10-21",
 "It&rsquo;s the end of the month. Your bank feed has a pile of transactions waiting, your receipts are scattered across your phone and your inbox, and you still don&rsquo;t know if the business made money. You&rsquo;ve heard AI can do bookkeeping now. You just don&rsquo;t trust it with your numbers.",
 '''<div class="callout"><b>Quick answer:</b> use AI for bookkeeping to <b>sort transactions, read receipts and explain your reports</b>, but never to replace reconciling or keeping records. Give it your category list, make it show a reason and a confidence level for every line, review the low-confidence ones yourself, then reconcile to your bank statement. That&rsquo;s the 3-pass method below.</div>

<h2>You&rsquo;re spending hours on bookkeeping that should take minutes</h2>
<p>Most of bookkeeping is sorting. Which category does this charge go in? Is this receipt a business expense? Did I already record this one?</p>
<p>Done by hand, every line is a small decision. A few hundred small decisions is a whole evening, every month. <b>That&rsquo;s the first problem: the work is slow, so it gets put off.</b></p>

<h2>And when you try AI, you don&rsquo;t know if it&rsquo;s right</h2>
<p>So you paste your transactions into a chatbot. It answers instantly, with total confidence. Then you notice it called a grocery run &ldquo;office supplies&rdquo; and added up a column wrong.</p>
<p><b>That&rsquo;s the second problem: AI is fast, but it doesn&rsquo;t know your business, and it never says &ldquo;I&rsquo;m not sure.&rdquo;</b></p>

<h2>What bad bookkeeping costs you</h2>
<p>Put the two problems together and you get the worst of both: books that are late <i>and</i> wrong.</p>
<ul>
<li><b>Wrong categories become wrong tax numbers.</b> Your Schedule C is built from these categories. A personal charge filed as a business expense is a deduction you can&rsquo;t support.</li>
<li><b>You&rsquo;re responsible either way.</b> The IRS holds you responsible for what&rsquo;s on your return, whoever, or whatever, prepared it.</li>
<li><b>Missing records can&rsquo;t be fixed later.</b> If a deduction is questioned, you need the receipt or invoice behind it, not an AI summary of it.</li>
<li><b>You fly blind.</b> If the books are months behind, you can&rsquo;t see profit, can&rsquo;t plan <a href="/estimated-taxes/quarterly-estimated-taxes-california/">estimated tax payments</a>, and find out about problems at tax time.</li>
</ul>

<h2>Picture your books done in under an hour a month</h2>
<p>Now imagine month-end looks like this. AI sorts every transaction and tells you which ones it isn&rsquo;t sure about. You check a short list, not the whole pile. Your books match your bank to the penny. Receipts are saved where you can find them.</p>
<p><b>You know your profit for the month, and you trust the number.</b> That&rsquo;s the goal: AI&rsquo;s speed with a person&rsquo;s judgment.</p>

<h2>How to use AI for bookkeeping: the 3-pass method</h2>
<p>The method has three passes. AI does the first, you do the second, and the third is the check that makes the books trustworthy.</p>

<h3>Pass 1: let AI sort</h3>
<ol>
<li><b>Export</b> last month&rsquo;s transactions from your bank or bookkeeping software as a spreadsheet file.</li>
<li><b>Remove sensitive details</b> such as full account numbers before you paste or upload anything.</li>
<li><b>Give it your categories.</b> Use the expense lines from Schedule C plus &ldquo;owner draw&rdquo; and &ldquo;owner contribution.&rdquo; Our <a href="/bookkeeping/do-your-own-bookkeeping/">bookkeeping guide</a> explains why.</li>
<li><b>Run the prompt below.</b> It forces a reason and a confidence level for every line.</li>
</ol>

<div class="callout"><b>Prompt you can copy:</b><br>&ldquo;You are helping me categorize transactions for a self-employed business. Use only these categories: [paste your list]. Rules: [for example, &lsquo;Shell, Chevron = car and truck expenses&rsquo;; &lsquo;transfers to savings = owner draw&rsquo;]. For each transaction, return the date, description, amount, category, a confidence level (high, medium or low) and a one-line reason. Mark anything that could be personal as low confidence. Don&rsquo;t total anything.&rdquo;</div>

<h3>Pass 2: you review the short list</h3>
<ol start="5">
<li><b>Review</b> every low-confidence line and anything over an amount you choose, such as $200. Accept the rest.</li>
<li><b>Match receipts</b> to the lines you reviewed, and save them. AI summaries don&rsquo;t replace the records the IRS expects you to keep.</li>
</ol>

<div class="callout"><b>Example (made-up data).</b> Three lines a run of the prompt might return:<br>
Oct 3 &middot; ADOBE *CREATIVE CLD &middot; $59.99 &rarr; Office expense &middot; high &middot; &ldquo;Recurring software subscription.&rdquo;<br>
Oct 9 &middot; COSTCO WHSE #0412 &middot; $214.37 &rarr; Supplies &middot; low &middot; &ldquo;Warehouse store; could be personal groceries.&rdquo;<br>
Oct 15 &middot; TRANSFER TO SAV 4471 &middot; $1,500.00 &rarr; Owner draw &middot; medium &middot; &ldquo;Transfer to savings; could be a tax set-aside.&rdquo;<br>
<b>How to check it:</b> open the Costco receipt before accepting the category, confirm the transfer went to your own account, and make sure every line appears exactly once compared with your bank export.</div>

<h3>Pass 3: reconcile</h3>
<ol start="7">
<li><b>Reconcile</b> the month against your bank statement in your bookkeeping software. <b>If the totals don&rsquo;t match, the categories don&rsquo;t matter yet.</b> Totals come from your software or spreadsheet, never from a chat answer.</li>
</ol>

<h2>Is it safe to use AI with your financial data?</h2>
<p>It can be, if you set it up right:</p>
<ul>
<li>Never paste Social Security numbers, full bank or card numbers, or passwords into an AI chat.</li>
<li>Check the tool&rsquo;s data settings, including whether your inputs can be used to train its models, and turn that off where you can.</li>
<li>If you handle other people&rsquo;s financial information, such as clients or employees, use a business plan with a clear data agreement, or leave that data out.</li>
</ul>

<h2>What if the AI gets it wrong?</h2>
<p>It will, sometimes. That&rsquo;s why the method never lets AI have the last word. It can&rsquo;t know your context, it can state outdated tax rules confidently, and it can slip on arithmetic across long tables. Check any tax rule against an IRS or state tax agency page, and let reconciliation catch the rest.</p>

<h2>Your monthly AI bookkeeping routine</h2>
<ul>
<li><b>Weekly:</b> snap receipts and let AI pull out the date, vendor and amount.</li>
<li><b>Month-end:</b> run the 3 passes: sort, review, reconcile.</li>
<li><b>Quarterly:</b> ask AI to summarize the quarter&rsquo;s profit, then check it against your profit and loss report before you pay estimated taxes.</li>
</ul>
<p>More methods like this are in our <a href="/ai-accounting/">AI for Accounting guides</a>. Or skip the routine entirely:</p>''',
 'Want the 3-pass method done for you every month? At <a href="CTAURL">Computatio</a>, AI does the sorting and an accountant reviews and reconciles every account, so your books are current and checked. Monthly Books is $500 a month.',
 [("IRS: Choosing a reputable tax preparer is vital to tax security","https://www.irs.gov/newsroom/choosing-a-reputable-tax-preparer-is-vital-to-tax-security"),
  ("IRS: What kind of records should I keep","https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep"),
  ("IRS: Instructions for Schedule C (Form 1040)","https://www.irs.gov/instructions/i1040sc"),
  ("IRS: About Schedule C (Form 1040)","https://www.irs.gov/forms-pubs/about-schedule-c-form-1040")],
 "how-to-use-ai-for-bookkeeping"),
article("/ai-accounting/ai-prompts-categorize-transactions/","/ai-accounting/","AI for Accounting",
 "AI Prompts to Categorize Business Transactions",
 "AI prompts to categorize business transactions (copy-paste)",
 "Copy-and-paste AI prompts to categorize business transactions into Schedule C lines, flag personal charges and catch mistakes before they hit your books.",
 "2026-10-26",
 "You opened ChatGPT, pasted in your bank transactions and typed &ldquo;categorize these.&rdquo; What came back looked tidy. But half the categories were made up, and you can&rsquo;t tell which half.",
 '''<div class="callout"><b>Quick answer:</b> the best AI prompts to categorize business transactions do four things. They <b>give the AI your exact category list</b> (for a sole proprietor, the Schedule C expense lines), state your own vendor rules, demand a confidence level and a reason for each line, and ban the AI from doing totals. Copy the five prompts below, run them in order, and review only what they flag.</div>

<h2>Your AI invents categories you never use</h2>
<p>Ask an AI to &ldquo;categorize&rdquo; with no list and it makes one up. You get &ldquo;Technology,&rdquo; &ldquo;Food &amp; Dining&rdquo; and &ldquo;Miscellaneous.&rdquo; None of those match the lines on your tax form.</p>
<p><b>A category that doesn&rsquo;t map to your return is just a second sorting job for later.</b></p>

<h2>And you don&rsquo;t know which answers to trust</h2>
<p>Every line comes back with the same calm confidence. The coffee shop, the hardware store, the transfer to savings. Nothing says &ldquo;I guessed on this one.&rdquo;</p>
<p>So you either check every line, which defeats the point, or check none, which is worse.</p>

<h2>What sloppy categorizing costs you</h2>
<ul>
<li><b>Wrong lines on your return.</b> Schedule C has fixed expense lines, from line 8 (Advertising) to line 27b (Other expenses). Your categories should land on them.</li>
<li><b>Meals at the wrong amount.</b> Business meals are generally only 50% deductible, so they need their own category, not a spot inside &ldquo;Supplies.&rdquo;</li>
<li><b>Personal charges posing as business ones.</b> An expense must be ordinary and necessary for your business. If a car or phone is used for both, you split the cost by business use.</li>
<li><b>Paying yourself recorded as an expense.</b> Amounts you pay yourself are not wages on Schedule C. They&rsquo;re owner draws.</li>
<li><b>A bank line isn&rsquo;t proof.</b> The IRS says proof of payment alone doesn&rsquo;t show you&rsquo;re entitled to a deduction. You still need the invoice or receipt.</li>
</ul>

<h2>Picture month-end with a 10-line review list</h2>
<p>You export the month. You paste one prompt. Back comes every transaction on a real Schedule C line, each with a reason. A short list is marked &ldquo;check this.&rdquo; You look at those, pull a few receipts, and reconcile.</p>
<p><b>You review the 10 lines that need you, not the 200 that don&rsquo;t.</b></p>

<h2>The copy-and-paste prompt library for categorizing transactions</h2>
<p>Run these five prompts in order, in the same chat. They work in ChatGPT, Claude, Gemini or Copilot. Before you start, export the month as a spreadsheet and <b>delete full account and card numbers</b>. Our <a href="/ai-accounting/financial-data-safety-ai/">data safety guide</a> covers the rest.</p>

<h3>Prompt 1: set the rules</h3>
<div class="callout"><b>Prompt you can copy:</b><br>&ldquo;You will categorize transactions for my sole proprietorship. Use only these categories: Advertising; Car and truck expenses; Commissions and fees; Contract labor; Insurance (other than health); Interest; Legal and professional services; Office expense; Rent or lease; Repairs and maintenance; Supplies; Taxes and licenses; Travel; Meals; Utilities; Other expenses (name it); Owner draw; Owner contribution; Transfer between my accounts; Income; Needs review. Never invent a new category. If unsure, use Needs review. Reply &lsquo;ready&rsquo; and wait.&rdquo;</div>
<p>Using a business entity, or have your own chart of accounts? Paste that list instead. Our <a href="/ai-accounting/chart-of-accounts-with-ai/">chart of accounts guide</a> shows how to build one.</p>

<h3>Prompt 2: teach it your vendors</h3>
<div class="callout"><b>Prompt you can copy:</b><br>&ldquo;Apply these rules before anything else: [vendor = category, for example &lsquo;GUSTO = Contract labor&rsquo;, &lsquo;transfers to account ending 4471 = Owner draw&rsquo;]. These are fixed. Mark lines you matched by a rule as &lsquo;rule.&rsquo;&rdquo;</div>

<h3>Prompt 3: categorize with a confidence level</h3>
<div class="callout"><b>Prompt you can copy:</b><br>&ldquo;Categorize the transactions below. Return a table: date, description, amount, category, confidence (high, medium, low), one-line reason. Mark as low anything that could be personal, any warehouse, grocery or big-box store, any restaurant, any payment to a person, and any transfer. Keep every row, in the same order. Don&rsquo;t add, merge or total anything. [paste transactions]&rdquo;</div>

<h3>Prompt 4: hunt for problems</h3>
<div class="callout"><b>Prompt you can copy:</b><br>&ldquo;Now list only the rows that may be wrong: possible personal spending, possible duplicates (same amount and vendor within 5 days), refunds coded as expenses, deposits that may not be income (loans, transfers, owner contributions), and anything in Other expenses. Say why for each.&rdquo;</div>

<h3>Prompt 5: build your rules for next month</h3>
<div class="callout"><b>Prompt you can copy:</b><br>&ldquo;From the rows I approved, write a list of vendor rules in the form &lsquo;vendor = category&rsquo;. Only include vendors that are always the same category. I&rsquo;ll paste this list into Prompt 2 next month.&rdquo;</div>
<p><b>Prompt 5 is what makes this faster every month:</b> your rule list grows, and the review list shrinks.</p>

<div class="callout"><b>Example (made-up data).</b> Four lines a run of Prompt 3 might return:<br>
Oct 2 &middot; GOOGLE *WORKSPACE &middot; $14.00 &rarr; Office expense &middot; high &middot; &ldquo;Monthly business software.&rdquo;<br>
Oct 8 &middot; HOME DEPOT #6621 &middot; $187.42 &rarr; Supplies &middot; low &middot; &ldquo;Big-box store; could be home repair.&rdquo;<br>
Oct 14 &middot; BLUE BOTTLE COFFEE &middot; $23.50 &rarr; Meals &middot; low &middot; &ldquo;Restaurant; business purpose unknown.&rdquo;<br>
Oct 20 &middot; ZELLE TO M RIVERA &middot; $600.00 &rarr; Needs review &middot; low &middot; &ldquo;Payment to a person; could be contract labor.&rdquo;<br>
<b>How to check it:</b> open the Home Depot receipt, write down who you met and why for the coffee, and confirm the Zelle payment against an invoice. Then count rows: the AI&rsquo;s table should have exactly as many rows as your export.</div>

<h2>How do you check AI&rsquo;s transaction categories?</h2>
<ol>
<li><b>Count the rows.</b> Same number in, same number out. A missing row is a missing expense.</li>
<li><b>Review every low and medium line,</b> plus anything over an amount you pick, such as $200.</li>
<li><b>Match receipts</b> for the lines you reviewed, and keep them. The IRS generally expects records for 3 years after you file, and longer in some cases.</li>
<li><b>Post the categories in your bookkeeping software or spreadsheet,</b> then <a href="/ai-accounting/ai-bank-reconciliation/">reconcile to your bank statement</a>. <b>Totals come from your software, never from the chat.</b></li>
</ol>

<h2>What these prompts can&rsquo;t do</h2>
<p>AI can&rsquo;t know why you bought something. It can&rsquo;t tell a client lunch from a personal one, or a work tool from a gift. It can also state a tax rule that is out of date. Treat its reason as a guess, and check tax rules on an IRS or state tax agency page. You&rsquo;re responsible for your return whoever, or whatever, sorted the numbers.</p>
<p>Not technical? You don&rsquo;t need to be. If you can copy a spreadsheet and paste text, you can run all five prompts. For the full monthly routine around them, read <a href="/ai-accounting/how-to-use-ai-for-bookkeeping/">how to use AI for bookkeeping</a> and our <a href="/bookkeeping/do-your-own-bookkeeping/">guide to doing your own bookkeeping</a>.</p>
<p>More prompt methods are in our <a href="/ai-accounting/">AI for Accounting guides</a> and the <a href="/bookkeeping/">bookkeeping hub</a>. Rather hand off the whole monthly job?</p>''',
 'Want the categorizing done for you? At <a href="CTAURL">Computatio</a>, AI does the sorting and an accountant reviews and reconciles every account each month. Monthly Books is $500 a month.',
 [("IRS: 2025 Schedule C (Form 1040)","https://www.irs.gov/pub/irs-prior/f1040sc--2025.pdf"),
  ("IRS: Instructions for Schedule C (Form 1040) (2025)","https://www.irs.gov/instructions/i1040sc"),
  ("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583"),
  ("IRS: Publication 463 (2025), Travel, Gift, and Car Expenses","https://www.irs.gov/publications/p463"),
  ("IRS: How long should I keep records?","https://www.irs.gov/businesses/small-businesses-self-employed/how-long-should-i-keep-records")],
 "ai-prompts-categorize-transactions"),
article("/ai-accounting/quickbooks-ai-banking-suggestions/","/ai-accounting/","AI for Accounting",
 "QuickBooks AI banking suggestions: review before you post",
 "QuickBooks AI banking suggestions: review before you post",
 "What the green, blue and orange QuickBooks AI banking signals mean, when to use Ready to post, and a month-end check that catches wrong matches.",
 "2026-10-27",
 "You open the QuickBooks banking page and every transaction already has a payee and a category. Some have a green check, some blue, some orange. It&rsquo;s tempting to select all and hit Post.",
 '''<div class="callout"><b>Quick answer:</b> as of October 27, 2026, QuickBooks Online&rsquo;s new banking page fills in payee and category with AI and marks each with a review signal. <b>Green</b> means a strong pattern in your own history, <b>blue</b> means some support but similar transactions vary, and <b>orange</b> means little or no history. Batch-post greens after a quick scan, confirm blues, open every orange, and reconcile at month-end. Suggestions come on all QuickBooks Online versions; the &ldquo;Ready to post&rdquo; batch is on Essentials, Plus and Advanced in the US.</div>

<h2>The suggestions look finished, but are they right?</h2>
<p>The AI fills the From/To and Match or Categorize columns for you. Every row looks done. Nothing tells you at a glance which ones it guessed.</p>
<p><b>A filled-in category is a suggestion, not a decision.</b> Posting it is the decision, and that part is still yours.</p>

<h2>And a wrong match is harder to spot than a wrong category</h2>
<p>A bad category is visible: the coffee shop says &ldquo;Rent.&rdquo; A bad match hides. The bank line gets tied to the wrong invoice or bill, or to nothing when it should have matched a record you already entered. That&rsquo;s how duplicates get in.</p>

<h2>What posting without looking costs you</h2>
<ul>
<li><b>Duplicated expenses or income.</b> If you entered a bill and then categorize the bank payment as a new expense, it&rsquo;s counted twice.</li>
<li><b>A habit copied forward.</b> Green signals come from your own history. If you coded something wrong for months, the AI learns the mistake and suggests it with confidence.</li>
<li><b>A tax deduction with no backup.</b> The IRS says proof of payment alone doesn&rsquo;t show you&rsquo;re entitled to a deduction. A posted bank line still needs the receipt or invoice behind it.</li>
<li><b>Messy fixes later.</b> Undoing a posted line is easy. Changing one that&rsquo;s already reconciled can throw off your balances.</li>
</ul>

<h2>Picture a 10-minute banking session</h2>
<p>You open Pending. You review the Ready to post batch, untick two lines, and post the rest. You open the handful of orange rows, pull receipts, and fix them. At month-end your category totals look normal and the reconciliation ties out.</p>
<p><b>Your time goes to the rows that need judgment, not the ones that repeat every month.</b></p>

<h2>What the QuickBooks AI banking signals mean</h2>
<p>Each pending row can show two signals: one for the category and one for the payee (From/To). Matches get their own green or blue badge.</p>
<table>
<tr><th>Signal</th><th>What QuickBooks says it means</th><th>What to do</th></tr>
<tr><td>Green check</td><td>A strong, consistent pattern in your history, or a payee that matches an existing customer or vendor</td><td>Scan the amount and required fields, then post</td></tr>
<tr><td>Blue info</td><td>Some support, but similar transactions were coded different ways. For payees, a new name pulled from the bank description</td><td>Confirm before posting; add a new payee only if it&rsquo;s real</td></tr>
<tr><td>Orange alert</td><td>Little data, such as no similar transactions in your books</td><td>Open it, get the receipt, set the category yourself</td></tr>
</table>
<p>Select a signal, then <b>More info</b>, to open the Suggestions panel and see why it picked that answer. Orange doesn&rsquo;t apply to matches: low-confidence matches are hidden, so use <b>Find match</b> when you know a record exists.</p>

<h2>The green-blue-orange method for QuickBooks AI banking suggestions</h2>
<ol>
<li><b>Open the page.</b> Go to All apps, then Accounting, then Bank transactions, and pick the <b>Pending</b> tab for the account.</li>
<li><b>Set your Ready to post rules first (Essentials and up).</b> In the feature&rsquo;s policy settings, set an <b>Amount exceeds</b> limit, such as $500, so big items always wait for you. Choose whether payee, class and location are required. A transaction that fails any check is held for review instead.</li>
<li><b>Review the batch.</b> Select <b>Review</b> on the banner, or filter to Ready to post. Untick anything that looks off: a personal-looking vendor, an odd amount, a payment to a person. Then post the rest.</li>
<li><b>Confirm every blue.</b> Check the category against what you actually bought. For a new payee, make sure it&rsquo;s a real vendor before adding it to your list.</li>
<li><b>Open every orange.</b> These are new to your books. Find the receipt, decide the category, and add a short memo.</li>
<li><b>Heed the &ldquo;potential match&rdquo; warning.</b> When QuickBooks thinks a record already exists, it shows this instead of a category. Select Find match. If the bill or invoice is there, match it; categorizing it as new would double-count it.</li>
<li><b>Fix mistakes from the Posted tab.</b> Find the line and select <b>Undo</b> in the Action column. It goes back to Pending. If it&rsquo;s already reconciled, stop and ask whoever reviews your books first.</li>
</ol>
<p>A rule you set in QuickBooks still wins: Intuit says the AI never overrides your bank rules or makes them auto-post. Our <a href="/ai-accounting/ai-prompts-categorize-transactions/">AI categorizing prompts</a> can help you decide what those rules should be.</p>

<div class="callout"><b>Example (made-up data).</b> Five pending lines for a one-person design studio:<br>
Oct 3 &middot; ADOBE *CREATIVE CLD &middot; $59.99 &rarr; Software &middot; green &middot; in the Ready to post batch. Post.<br>
Oct 9 &middot; COSTCO WHSE #0412 &middot; $212.80 &rarr; Supplies &middot; blue. Receipt shows half was groceries. Split it: business part to Supplies, rest to Owner draw.<br>
Oct 12 &middot; DEPOSIT ACME CO &middot; $1,800.00 &rarr; potential match warning. Find match shows open invoice #1043 for $1,800. Match it, don&rsquo;t categorize as new income.<br>
Oct 18 &middot; SQ *RIVERSIDE PRINT &middot; $146.00 &rarr; Advertising &middot; orange. New vendor. Receipt confirms flyers. Post with a memo.<br>
Oct 25 &middot; ADOBE *CREATIVE CLD &middot; $59.99 &rarr; Software &middot; green. Second charge this month. Check the card statement before posting: it could be a duplicate download.</div>

<h2>How to check QuickBooks AI suggestions at month-end</h2>
<ol>
<li><b>Compare category totals to last month.</b> Run a profit and loss by month. A category that jumped or vanished usually means the AI picked a new habit.</li>
<li><b>Scan Uncategorized and Ask My Accountant-type accounts.</b> They should be empty or explained.</li>
<li><b>Look for repeats:</b> same vendor, same amount, a few days apart.</li>
<li><b><a href="/ai-accounting/ai-bank-reconciliation/">Reconcile each account</a></b> to the bank statement. <b>If it doesn&rsquo;t tie out, something was posted wrong or twice.</b></li>
<li><b>Keep the receipts.</b> The IRS generally expects records for 3 years after you file, and longer in some cases.</li>
</ol>

<h2>Is it safe to trust the AI, and what can&rsquo;t it do?</h2>
<p>The suggestions use your own history and the bank&rsquo;s description. They can&rsquo;t know why you bought something, or whether a big-box purchase was half personal. New company files may not show green match badges until you&rsquo;ve accepted that kind of match a few times. Prefer the old screen? QuickBooks offers <b>Switch to previous version</b>.</p>
<p>You don&rsquo;t need to be technical. If you can read three colors and open a receipt, you can run this method. For the bigger routine, see <a href="/ai-accounting/how-to-use-ai-for-bookkeeping/">how to use AI for bookkeeping</a> and our <a href="/bookkeeping/">bookkeeping guides</a>.</p>
<p>Rather have someone else run the banking page every month?</p>''',
 'Want the review done for you? At <a href="CTAURL">Computatio</a>, AI does the first pass and an accountant reviews and reconciles every account each month. Monthly Books is $500 a month.',
 [("Intuit QuickBooks: Learn about updates to the new AI-powered banking page","https://quickbooks.intuit.com/learn-support/en-us/help-article/matching-rules/learn-updates-new-ai-powered-banking-page/L0hR7A9Zf_US_en_US"),
  ("Intuit QuickBooks: Use Ready to post in QuickBooks Online","https://quickbooks.intuit.com/learn-support/en-us/help-article/account-management/use-ready-post-quickbooks-online/L9jzjf8Xe_US_en_US"),
  ("Intuit QuickBooks: How AI suggestions help match and categorize bank transactions","https://quickbooks.intuit.com/learn-support/en-us/help-article/bank-transactions/ai-suggestions-help-match-categorize-bank/L8FHOh4AD_US_en_US"),
  ("Intuit QuickBooks: Unmatch or move downloaded bank transactions","https://quickbooks.intuit.com/learn-support/en-us/help-article/bank-registers/unmatch-downloaded-bank-transactions-move-another/L71oaBb86_US_en_US"),
  ("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583")],
 "quickbooks-ai-banking-suggestions"),
article("/ai-accounting/ai-bank-reconciliation/","/ai-accounting/","AI for Accounting",
 "AI Reconciliation: How to Reconcile Your Bank Account With AI",
 "AI reconciliation: how to reconcile your bank account with AI",
 "AI reconciliation in plain English: free prompts to match your bank statement to your books, find missing and duplicate lines, and check the result.",
 "2026-10-28",
 "Your bank says one number. Your books say another. You scroll both lists line by line, trying to spot the $43.17 that doesn&rsquo;t match, and an hour later you still can&rsquo;t find it.",
 '''<div class="callout"><b>Quick answer:</b> AI reconciliation means using an AI chat such as ChatGPT, Claude or Gemini to match each line on your bank statement to a line in your books and explain whatever is left over, while your bookkeeping software, not the AI, confirms that the balances agree. Export both lists for the same month, remove account numbers, run the two prompts below, fix the leftovers in your software, and finish the reconciliation there.</div>

<h2>You can&rsquo;t find why the balances don&rsquo;t match</h2>
<p>Two lists, a few hundred lines each, and a gap you can&rsquo;t explain. Is it a missing entry? A typo? A charge you recorded twice?</p>
<p><b>A gap of a few dollars can hide several errors that partly cancel out.</b> That&rsquo;s why eyeballing totals rarely finds it.</p>

<h2>And you&rsquo;re not sure AI can be trusted with numbers</h2>
<p>You&rsquo;ve heard AI can read a bank statement in seconds. You&rsquo;ve also seen it add a column wrong with full confidence. So you don&rsquo;t know whether it saves you an hour or adds a new mistake.</p>
<p>Both are true. The method below uses AI only for the part it&rsquo;s good at.</p>

<h2>What skipping reconciliation costs you</h2>
<ul>
<li><b>Errors stay in your books.</b> The IRS describes reconciling as the way to confirm your balance, make sure bank charges are recorded, and correct mistakes. Skip it, and missing or doubled lines flow into your profit.</li>
<li><b>Your tax return starts from wrong numbers.</b> A duplicated expense lowers your profit on paper. A missed deposit raises it. Either way, the return doesn&rsquo;t match reality.</li>
<li><b>A bank line doesn&rsquo;t prove the deduction.</b> The IRS says proof of payment alone doesn&rsquo;t show you&rsquo;re entitled to a deduction. You still need the invoice or receipt behind it.</li>
<li><b>Months pile up.</b> One month takes minutes. Six months of unreconciled accounts take days, and old charges are harder to remember.</li>
</ul>

<h2>Picture month-end in 20 minutes</h2>
<p>The statement arrives. You export two files and paste one prompt. Back comes a short list: one deposit missing from your books, one charge entered twice, two checks that haven&rsquo;t cleared. You fix two lines, and the reconciliation ties out.</p>
<p><b>You spend your time on the four lines that need you, not the 200 that already match.</b></p>

<h2>Why bank and book balances differ</h2>
<p>A difference doesn&rsquo;t always mean a mistake. The IRS lists three normal reasons your bank balance and your book balance can differ at month-end:</p>
<ul>
<li>bank charges you haven&rsquo;t recorded yet,</li>
<li>deposits you made after the statement date, and</li>
<li>checks you wrote that haven&rsquo;t cleared.</li>
</ul>
<p>Everything else, such as a missing entry, a duplicate or a wrong amount, is an error to fix. <b>AI bank reconciliation is about sorting every difference into one of those two groups.</b></p>

<h2>The match-and-explain method for AI bank reconciliation</h2>
<p>These prompts work in ChatGPT, Claude, Gemini or Copilot. You don&rsquo;t need to be technical: if you can download a file and paste text, you can do this.</p>
<ol>
<li><b>Export two files for the same month.</b> From your bank, download the statement as a CSV or spreadsheet. From your bookkeeping software or spreadsheet, export every entry for that account and month.</li>
<li><b>Remove sensitive details.</b> Delete full account and card numbers, and keep only date, description and amount. Our <a href="/ai-accounting/financial-data-safety-ai/">data safety guide</a> covers the rest.</li>
<li><b>Run Prompt 1</b> to pair the lines.</li>
<li><b>Run Prompt 2</b> to sort what&rsquo;s left over.</li>
<li><b>Fix the errors in your books,</b> not in the chat.</li>
<li><b>Reconcile in your software,</b> and let it do the math.</li>
</ol>

<h3>Prompt 1: match the lines</h3>
<div class="callout"><b>Prompt you can copy:</b><br>&ldquo;I&rsquo;m reconciling one bank account for [month]. List A is the bank statement. List B is my book entries. Match each line in A to one line in B with the same amount and a date within 5 days. Return three tables: matched pairs; lines only in A; lines only in B. Keep every row. Don&rsquo;t merge, round, total or add anything. If two lines could match, put both in a fourth table called &lsquo;unsure&rsquo;. List A: [paste]. List B: [paste].&rdquo;</div>

<h3>Prompt 2: explain the leftovers</h3>
<div class="callout"><b>Prompt you can copy:</b><br>&ldquo;For each line that only appears in one list, suggest the most likely reason: bank fee not yet recorded, deposit after the statement date, check not yet cleared, missing from my books, possible duplicate, or amount typo (same vendor, different amount). Give one line of reasoning each. Mark anything you&rsquo;re unsure about as &lsquo;needs review&rsquo;. Don&rsquo;t calculate balances.&rdquo;</div>
<p><b>Notice what the prompts never ask for: a balance.</b> Matching and explaining are pattern work, which AI handles well. Arithmetic across long tables is where it slips.</p>

<div class="callout"><b>Example (made-up data).</b> A one-person consulting business, September checking account. Prompt 1 matched 61 of 65 statement lines. Prompt 2 sorted the rest:<br>
Sep 30 &middot; MONTHLY SERVICE FEE &middot; $12.00 &rarr; only on statement &middot; &ldquo;Bank fee not yet recorded.&rdquo;<br>
Sep 18 &middot; DEPOSIT NORTHSIDE LLC &middot; $1,250.00 &rarr; only on statement &middot; &ldquo;Missing from books; check for an open invoice.&rdquo;<br>
Sep 22 &middot; CANVA &middot; $15.00 &rarr; in books twice, on statement once &middot; &ldquo;Possible duplicate.&rdquo;<br>
Sep 28 &middot; CHECK 1042 &middot; $400.00 &rarr; only in books &middot; &ldquo;Check not yet cleared.&rdquo;<br>
<b>How to check it:</b> record the $12 fee, match the $1,250 deposit to the client&rsquo;s invoice, delete the second Canva entry after confirming one charge on the statement, and leave check 1042 as outstanding. Then reconcile in your software: the adjusted bank balance should equal your book balance.</div>

<h2>How do you check an AI bank reconciliation?</h2>
<ol>
<li><b>Count the rows.</b> Matched pairs plus leftovers must equal the number of lines in each list. A missing row is a missing transaction.</li>
<li><b>Spot-check five matched pairs</b> against the statement, including the largest one.</li>
<li><b>Confirm every &ldquo;unsure&rdquo; and &ldquo;needs review&rdquo; line</b> yourself, with the receipt or invoice in hand.</li>
<li><b>Let your software do the final math.</b> Following the IRS steps, the adjusted bank balance must equal your adjusted book balance. <b>If the software doesn&rsquo;t tie out, you&rsquo;re not done, whatever the chat said.</b></li>
<li><b>Save the statement and your reconciliation report.</b> The IRS generally expects records for 3 years after you file, and longer in some cases. Electronic copies must meet the same standards as paper ones.</li>
</ol>

<h2>What AI can&rsquo;t do in bank reconciliation</h2>
<ul>
<li><b>It can&rsquo;t see your bank.</b> It only knows what you paste. A wrong export means a wrong answer.</li>
<li><b>It can&rsquo;t sign off.</b> Reconciling is done when your books and the statement agree in your software, not when a chat says so.</li>
<li><b>It can&rsquo;t tell you why you spent money.</b> A match proves a charge happened, not that it was a business expense.</li>
<li><b>It can be confidently wrong.</b> Two $15 charges in one month may be a duplicate, or two real purchases. Only the statement and receipts settle it.</li>
</ul>
<p>Using QuickBooks? Its banking page can match transactions for you; see <a href="/ai-accounting/quickbooks-ai-banking-suggestions/">how to review QuickBooks AI banking suggestions</a>. Still sorting categories first? Start with our <a href="/ai-accounting/ai-prompts-categorize-transactions/">AI prompts to categorize transactions</a>, then come back here. For the whole monthly routine, read <a href="/ai-accounting/how-to-use-ai-for-bookkeeping/">how to use AI for bookkeeping</a>.</p>
<h2>AI reconciliation FAQ</h2>
<dl class="faq">
<dt>Can AI reconcile my bank account by itself?</dt>
<dd>No. AI can match lines and suggest why the rest don&rsquo;t match, but it can&rsquo;t see your bank or sign off. The reconciliation is done when your bookkeeping software shows the adjusted bank balance equal to your book balance.</dd>
<dt>Is it safe to paste a bank statement into ChatGPT or Claude?</dt>
<dd>Remove full account and card numbers first and keep only the date, description and amount. Our <a href="/ai-accounting/financial-data-safety-ai/">data safety guide</a> covers which settings to check before you paste anything.</dd>
<dt>How often should I reconcile my bank account?</dt>
<dd>Every month. The IRS recommends reconciling your checking account each month.</dd>
<dt>Does QuickBooks Online use AI for reconciliation?</dt>
<dd>QuickBooks Online&rsquo;s banking page uses AI suggestions to match and categorize downloaded transactions, which you still review and accept. See <a href="/ai-accounting/quickbooks-ai-banking-suggestions/">how to review QuickBooks AI banking suggestions</a>.</dd>
<dt>Does this work for a credit card account?</dt>
<dd>Yes. Use the card statement as List A and your card entries as List B, and run the same two prompts. Check refunds and the payments you made to the card closely, since they are easy to leave out of the books.</dd>
</dl>
<p>Rather have someone else tie out every account each month?</p>''',
 'Want reconciliation done for you? At <a href="CTAURL">Computatio</a>, AI does the matching and an accountant reviews and reconciles every account each month. Monthly Books is $500 a month.',
 [("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583"),
  ("IRS: How long should I keep records?","https://www.irs.gov/businesses/small-businesses-self-employed/how-long-should-i-keep-records"),
  ("Intuit QuickBooks: How AI suggestions help match and categorize bank transactions","https://quickbooks.intuit.com/learn-support/en-us/help-article/bank-transactions/ai-suggestions-help-match-categorize-bank/L8FHOh4AD_US_en_US")],
 "ai-bank-reconciliation"),
article("/ai-accounting/irs-iris-1099-e-filing-fire-retiring/","/ai-accounting/","AI for Accounting",
 "IRS FIRE is closing: e-file 1099s with IRIS instead",
 "IRS FIRE is closing: e-file 1099s with IRIS instead",
 "IRS FIRE stops taking 1099s on Nov. 19, 2026. How to get an IRIS TCC now, e-file 1099-NECs free in IRIS, and use AI to prep your vendor list safely.",
 "2026-10-29",
 "You filed your contractors&rsquo; 1099s through FIRE last year. This year, that door closes before filing season even opens. And the new system needs a code you don&rsquo;t have yet.",
 '''<div class="callout"><b>Quick answer:</b> as of October 29, 2026, the IRS says <b>November 19, 2026, at 3 p.m. Eastern</b> is the last day to file information returns through FIRE. FIRE users must file tax year 2026 Forms 1099 through <b>IRIS</b>, the IRS&rsquo;s Information Returns Intake System, in the 2027 filing season. IRIS needs its own Transmitter Control Code (TCC), and the IRS says to allow up to 45 calendar days to process the application. <b>Apply now.</b> The IRIS Taxpayer Portal is free and takes typed-in forms or a CSV upload.</div>

<h2>Your FIRE login won&rsquo;t file your 2026 1099s</h2>
<p>FIRE, the IRS&rsquo;s older e-file system for information returns, is being retired. The IRS has already stopped taking new FIRE TCC applications. Existing applications can be updated only through November 9, 2026, and then become read-only.</p>
<p><b>After January 1, 2027, IRIS is the only IRS e-file system for information returns</b>, including current-year, prior-year and corrected returns.</p>

<h2>And your new IRIS code takes weeks</h2>
<p>A FIRE TCC doesn&rsquo;t carry over. IRIS uses a 5-digit TCC that works only in IRIS. The IRS&rsquo;s IRIS portal guide says to allow up to 45 calendar days for the application, and the approval letter comes by mail.</p>
<p>Form 1099-NEC is due to your contractors and to the IRS by January 31. For 2026 forms that date is a Sunday, so the due date moves to the next business day: <b>Monday, February 1, 2027</b>.</p>

<h2>What waiting costs you</h2>
<ul>
<li><b>A scramble in January.</b> Apply in mid-December and 45 days lands you near the end of January, right at the deadline.</li>
<li><b>Paper may not be an option.</b> If you file 10 or more information returns in total (all types added together), the IRS requires you to e-file them.</li>
<li><b>Wrong forms from messy records.</b> Your 1099s are only as right as your vendor totals. A missing payment or a card payment counted by mistake goes straight onto the form.</li>
</ul>

<h2>Picture January with the code already in hand</h2>
<p>Your IRIS TCC letter came in November. In early January you close the year, run one AI prompt on your vendor payments, and get a short list: who needs a 1099-NEC, how much, and what&rsquo;s missing. You fill the IRS template, upload it, and download the copies for your contractors.</p>
<p><b>The work that needs you is a handful of judgment calls, not a hunt through twelve months of payments.</b></p>

<h2>Step 1: Get your IRIS TCC now</h2>
<p>Following the IRS&rsquo;s IRIS Taxpayer Portal guide (Publication 5717):</p>
<ol>
<li>Go to the IRS page <b>IRIS Application for TCC</b> and select the button to access the application.</li>
<li>Sign in, or create an account.</li>
<li>On <b>Select Your Organization</b>, choose <b>Individual</b>.</li>
<li>Select <b>New Application</b>, then <b>IRIS Application for TCC</b>, and complete it.</li>
<li>Each Responsible Official signs the submission page with their 5-digit PIN.</li>
</ol>
<p>If it sits in &ldquo;Submitted Pending Review&rdquo; for more than 45 days, the guide says to contact the help desk.</p>

<h2>Step 2: Use AI to build your 1099 vendor list</h2>
<p>AI is good at sorting a year of payments into per-vendor totals and flagging gaps. It should never see a Social Security number or EIN. <b>Mask every TIN before you paste anything</b>, and add the real numbers yourself, offline. Our <a href="/ai-accounting/financial-data-safety-ai/">financial data safety guide</a> covers what else to strip out.</p>
<ol>
<li>Export every 2026 payment to non-employees from your books: date, payee, amount, payment method, and what it was for.</li>
<li>Replace names with your own vendor IDs if you like, and delete any TIN or bank details.</li>
<li>Paste the export into any AI tool with the prompt below.</li>
</ol>

<div class="callout"><b>Prompt:</b> &ldquo;Below are my 2026 business payments to outside people and companies. Group them by payee and total each one. For each payee, list: total paid by check, ACH or cash; total paid by credit card, payment card or a payment app; whether the payee is a corporation (answer &lsquo;unknown&rsquo; if the data doesn&rsquo;t say); and whether the services were legal services. Flag any payee whose check, ACH and cash total is $2,000 or more. Do not add numbers that aren&rsquo;t in the data. List any payment you couldn&rsquo;t assign to a payee.&rdquo;</div>

<p>The prompt splits payment methods because the IRS says payments made with a credit card or payment card aren&rsquo;t reported on Form 1099-NEC or 1099-MISC; they belong on Form 1099-K. Payments to corporations are generally exempt, except payments for legal services. For tax year 2026, the reporting threshold for nonemployee compensation is <b>$2,000</b>; see our <a href="/deductions/1099-nec-2000-threshold/">guide to the $2,000 threshold</a>.</p>

<div class="callout"><b>Example (made-up data).</b> A one-person marketing studio, 2026:<br>
V-01 &middot; freelance designer &middot; $4,800 by ACH &middot; not a corporation &rarr; <b>1099-NEC, $4,800</b><br>
V-02 &middot; copywriter &middot; $1,650 by check + $900 by card &rarr; the check total is under $2,000, so no 1099-NEC. Card payments are reported on Form 1099-K instead, not by you.<br>
V-03 &middot; web developer, Inc. &middot; $6,000 by ACH &rarr; corporation, not legal services. Generally no 1099-NEC. Confirm the corporate status in your vendor file.<br>
V-04 &middot; law office, PC &middot; $2,500 by check for a contract review &rarr; legal services. The corporation exemption doesn&rsquo;t apply. Check the instructions for which box to use.<br>
One $350 payment had no payee &rarr; find the receipt before you file.</div>

<h2>Step 3: How to check the AI&rsquo;s 1099 list</h2>
<ol>
<li><b>Tie each total to your vendor ledger.</b> Run a 2026 expense-by-vendor report in your books. Every flagged total must match it to the cent.</li>
<li><b>Add it all up.</b> The AI&rsquo;s totals for all payees should equal the total of the export you pasted. A gap means a dropped or doubled payment.</li>
<li><b>Confirm every &ldquo;unknown&rdquo;</b> (corporation status, payment method) from your own records, not the AI&rsquo;s guess.</li>
<li><b>Reconcile December first.</b> If the year&rsquo;s last month isn&rsquo;t reconciled, the totals may be short. Our <a href="/ai-accounting/ai-bank-reconciliation/">AI bank reconciliation guide</a> shows how.</li>
</ol>

<h2>Step 4: File in the IRIS Taxpayer Portal</h2>
<ol>
<li>Sign in and add your business under <b>Issuer Management</b>.</li>
<li>For a few forms, use <b>Start New Form</b> and type them in.</li>
<li>For more, select <b>Upload CSV with Form Data</b>, choose the form type, and download the IRS template. The IRS accepts only its own templates, and one upload holds one tax year and one form type.</li>
<li>Type your checked list into a fresh template. The IRS warns against copying and pasting from another CSV into it, and recommends a new template each time.</li>
<li>Leave empty money cells blank, not $0.00. Use Y or N in check-box fields. Save as <b>CSV UTF-8 (Comma delimited)</b>.</li>
<li>Add each payee&rsquo;s real TIN yourself, on your own computer, never in a chatbot.</li>
<li>After you submit, download the recipient copies from the portal and send them by the due date. Our <a href="/deductions/send-1099-nec-by-january-31/">January deadline guide</a> covers how.</li>
</ol>
<p>Made a mistake? IRIS also takes corrections and automatic extension requests. Filing large volumes through software? The IRS offers IRIS Application to Application (A2A) for that.</p>

<h2>What AI can&rsquo;t do for your 1099s</h2>
<ul>
<li><b>It can&rsquo;t confirm a payee&rsquo;s tax status.</b> Whether a vendor is a corporation comes from your records, not from its name.</li>
<li><b>It can&rsquo;t file for you.</b> The TCC, the upload and the signature are yours.</li>
<li><b>It can be confidently wrong.</b> Treat its totals as a draft until they tie to your books.</li>
</ul>
<p>You don&rsquo;t need to be technical. If you can export a report and fill a spreadsheet, you can do this. For more, see our <a href="/ai-accounting/">AI for Accounting guides</a> and our <a href="/deductions/">deductions guides</a>.</p>
<p>Not sure who needs a 1099, or how to set up IRIS for your business?</p>''',
 'Not sure where you stand? <a href="CTAURL">Book a free 20-minute call with Computatio</a> to go through your contractor payments and your filing plan.',
 [("IRS: Information return e-file system transitioning to a new platform (IR-2026-99)","https://www.irs.gov/newsroom/irs-reminder-information-return-e-file-system-transitioning-to-a-new-platform"),
  ("IRS: Filing Information Returns Electronically (FIRE)","https://www.irs.gov/e-file-providers/filing-information-returns-electronically-fire"),
  ("IRS: E-file information returns with IRIS","https://www.irs.gov/filing/e-file-information-returns-with-iris"),
  ("IRS: Publication 5717, IRIS Taxpayer Portal User Guide","https://www.irs.gov/pub/irs-pdf/p5717.pdf"),
  ("IRS: Instructions for Forms 1099-MISC and 1099-NEC","https://www.irs.gov/instructions/i1099mec")],
 "irs-iris-1099-e-filing-fire-retiring"),
article("/ai-accounting/can-ai-do-your-accounting/","/ai-accounting/","AI for Accounting",
 "Can AI Do Your Accounting? What It Gets Right and Wrong",
 "Can AI do your accounting? What it gets right and wrong",
 "Can AI do your accounting? See which bookkeeping tasks AI handles well, where it gets things wrong, and a simple test to check it on your own books.",
 "2026-10-30",
 "You keep hearing that AI can run your books now. You open a chatbot, paste in a month of transactions, and get a tidy answer in seconds. Then a question nags at you: is any of this right?",
 '''<div class="callout"><b>Quick answer:</b> AI can do <b>part</b> of your accounting well: sorting transactions, reading receipts, matching lines and explaining reports in plain English. It gets things wrong when a task needs your business context, current tax rules, or exact math across long tables. It can&rsquo;t reconcile your accounts for you, keep your records, or take responsibility for your return. <b>Use AI to draft, and use your books, receipts and official rules to check.</b></div>

<h2>You don&rsquo;t know what to hand over to AI</h2>
<p>Some say AI will replace bookkeeping. Others say never trust it with money. Neither helps on a Tuesday night with 140 unsorted transactions.</p>
<p><b>The real question isn&rsquo;t &ldquo;can AI do accounting?&rdquo; It&rsquo;s &ldquo;which parts, and how do I check them?&rdquo;</b></p>

<h2>And you&rsquo;ve seen it be wrong with total confidence</h2>
<p>Maybe it labeled a family dinner as a business meal. Maybe it gave you a total that was off by a few hundred dollars. It never said &ldquo;I&rsquo;m not sure.&rdquo;</p>
<p>That&rsquo;s the hard part. A wrong answer from AI looks exactly like a right one.</p>

<h2>What a wrong AI answer costs you</h2>
<ul>
<li><b>You&rsquo;re responsible, not the tool.</b> The IRS says taxpayers are ultimately responsible for all the information on their return, no matter who prepares it. That includes a chatbot.</li>
<li><b>A bank line isn&rsquo;t proof.</b> IRS Publication 583 says proof of payment alone doesn&rsquo;t show you&rsquo;re entitled to a deduction. You still need the receipt or invoice, and AI can&rsquo;t create those for you.</li>
<li><b>Old rules sound current.</b> AI often learned from years of articles. For example, restaurant meals were 100% deductible only for amounts paid in 2021 and 2022. The normal rule, generally a 50% limit, applies again. An AI that remembers the old rule can overstate your deduction.</li>
<li><b>Wrong categories become wrong tax numbers.</b> To be deductible, the IRS says an expense must be ordinary (common in your field) and necessary (helpful and appropriate for your business). AI can&rsquo;t know which of your purchases meet that test.</li>
</ul>
<div class="callout"><b>State note.</b> States don&rsquo;t always follow federal changes. California, for example, did not adopt the temporary federal 100% restaurant meal deduction for 2021 and 2022. When AI states a tax rule, ask which year and which government it applies to, then check that agency&rsquo;s own page.</div>

<h2>Picture AI doing the busywork while you make the calls</h2>
<p>AI sorts the month and flags the 12 lines it&rsquo;s unsure about. It reads your receipt photos and fills in date, vendor and amount. It tells you in two sentences why profit dropped. You spend 20 minutes on judgment calls, and your software confirms the books match the bank.</p>
<p><b>You get AI&rsquo;s speed without betting your tax return on its guesses.</b></p>

<h2>What AI gets right in accounting, and what it gets wrong</h2>
<p>Here&rsquo;s how common bookkeeping tasks sort out. Green means AI does it well. Yellow means AI drafts and you check. Red means AI can&rsquo;t do it for you.</p>
<table class="tbl">
<tr><th>Task</th><th>Rating</th><th>Why</th></tr>
<tr><td>Suggesting categories for transactions</td><td>Green</td><td>Pattern work. Give it your category list and rules.</td></tr>
<tr><td>Reading receipts and invoices</td><td>Green</td><td>Pulls date, vendor and amount fast. Check blurry photos.</td></tr>
<tr><td>Matching bank lines to book entries</td><td>Green</td><td>Good at pairing; bad at the final balance.</td></tr>
<tr><td>Explaining a profit and loss report</td><td>Green</td><td>Turns numbers into plain English.</td></tr>
<tr><td>Totals and percentages across long tables</td><td>Yellow</td><td>Can slip. Let your software or spreadsheet do the math.</td></tr>
<tr><td>Business vs. personal calls</td><td>Yellow</td><td>Needs your context. Review anything it marks unsure.</td></tr>
<tr><td>Tax rules, rates and deadlines</td><td>Yellow</td><td>May be outdated. Check the IRS or state agency page.</td></tr>
<tr><td>Reconciling and signing off</td><td>Red</td><td>Done only when your software ties out to the statement.</td></tr>
<tr><td>Keeping your records</td><td>Red</td><td>You keep the receipts and statements, not a chat summary.</td></tr>
<tr><td>Responsibility for your return</td><td>Red</td><td>Always yours.</td></tr>
</table>

<h2>The traffic-light test: check AI on your own books</h2>
<p>Don&rsquo;t take our table on trust. Test AI on a month you know is right. These steps work in ChatGPT, Claude, Gemini or Copilot, and you don&rsquo;t need to be technical.</p>
<ol>
<li><b>Pick a month you&rsquo;ve already reconciled.</b> You know the right answers, so you can grade the AI.</li>
<li><b>Export that month&rsquo;s transactions</b> from your bank or bookkeeping software. Keep date, description and amount only. Remove account numbers and anything personal; see our <a href="/ai-accounting/financial-data-safety-ai/">data safety guide</a>.</li>
<li><b>Run the test prompt below.</b> It asks for categories, confidence levels and a flag list, but no totals.</li>
<li><b>Grade the answers</b> against your reconciled books.</li>
<li><b>Sort your tasks into green, yellow and red</b> based on what you saw, then use the matching guide for each green task.</li>
</ol>

<div class="callout"><b>Prompt you can copy:</b><br>&ldquo;I&rsquo;m testing how well you handle my bookkeeping. Here are one month of transactions for a [type of business]. Use only these categories: [paste list]. For each line, return date, description, amount, suggested category, confidence (high, medium or low) and a one-line reason. Mark anything that could be personal, or that needs a receipt to decide, as low confidence. Then list every tax rule you relied on, with the tax year it applies to. Don&rsquo;t calculate any totals. Transactions: [paste].&rdquo;</div>
<p><b>The last instruction matters most.</b> Asking AI to name each rule and its tax year turns a hidden guess into something you can check.</p>

<div class="callout"><b>Example (made-up data).</b> A freelance designer tests one reconciled month of 48 transactions:<br>
Categories: 44 of 48 matched her books. The 4 misses were all marked low or medium confidence.<br>
Oct 8 &middot; THAI GARDEN &middot; $86.40 &rarr; Meals &middot; low &middot; &ldquo;Could be personal; needs receipt and business purpose.&rdquo;<br>
Rule it listed: &ldquo;Business meals 100% deductible.&rdquo; &rarr; <b>Wrong for this year.</b> That was a 2021&ndash;2022 rule; meals are generally limited to 50%.<br>
Oct 21 &middot; TRANSFER TO SAVINGS &middot; $2,000.00 &rarr; Owner draw &middot; medium &middot; &ldquo;Transfer to own account; not an expense.&rdquo; &rarr; Correct.<br>
<b>Her verdict:</b> categories are green if she reviews the low-confidence lines. Tax rules are yellow: check every one. Totals stay in her software.</div>

<h2>How do you check AI&rsquo;s accounting work?</h2>
<ol>
<li><b>Count the rows.</b> Every transaction you pasted should come back once. A missing row is a missing expense or deposit.</li>
<li><b>Review every low-confidence line</b> with the receipt or invoice in hand.</li>
<li><b>Check each tax rule</b> on the IRS or your state tax agency&rsquo;s site, for the right tax year.</li>
<li><b>Reconcile in your software.</b> The IRS says to reconcile your checking account each month. <b>If the software doesn&rsquo;t tie out, the books aren&rsquo;t done, whatever the chat said.</b></li>
<li><b>Keep the source records.</b> The IRS generally expects records for 3 years after you file. Some cases need longer: 6 years if you left out more than 25% of your gross income, 7 years for a bad debt or worthless securities loss, and at least 4 years for employment tax records. Electronic records must meet the same rules as paper.</li>
</ol>

<h2>Is it safe to let AI do your accounting?</h2>
<p>It can be. Never paste Social Security numbers, full account numbers or passwords, and turn off training on your inputs where you can.</p>

<h2>Where to start with your green tasks</h2>
<p>Start with sorting: our <a href="/ai-accounting/ai-prompts-categorize-transactions/">AI prompts to categorize transactions</a>. Then match lines with <a href="/ai-accounting/ai-bank-reconciliation/">AI bank reconciliation</a>, and put it all together with <a href="/ai-accounting/how-to-use-ai-for-bookkeeping/">the 3-pass AI bookkeeping method</a>. Receipts next? See <a href="/ai-accounting/ai-receipt-scanning/">AI receipt scanning</a>.</p>
<p>Or hand the green, yellow and red tasks to someone who checks all three:</p>''',
 'Want AI speed with a person checking the work? At <a href="CTAURL">Computatio</a>, AI does the sorting and matching, and an accountant reviews and reconciles every account each month. Monthly Books is $500 a month.',
 [("IRS: What taxpayers should know when choosing a tax professional","https://www.irs.gov/newsroom/what-taxpayers-should-know-when-choosing-a-tax-professional"),
  ("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583"),
  ("IRS: How long should I keep records?","https://www.irs.gov/businesses/small-businesses-self-employed/how-long-should-i-keep-records"),
  ("IRS: Notice 2021-25, temporary 100% deduction for business meals","https://www.irs.gov/pub/irs-drop/n-21-25.pdf"),
  ("California FTB: 2022 Instructions for Schedule CA (540)","https://www.ftb.ca.gov/forms/2022/2022-540-ca-instructions.html")],
 "can-ai-do-your-accounting"),
article("/ai-accounting/separate-business-personal-expenses-ai/","/ai-accounting/","AI for Accounting",
 "Separate Business and Personal Expenses With AI",
 "Separate business and personal expenses with AI",
 "How to separate business and personal expenses with AI: a prompt that flags mixed charges, a made-up example, and the IRS rules to check it against.",
 "2026-11-04",
 "Your business card paid for groceries. Your personal card paid for a software plan. Now tax time is coming, and you have to work out which charges belong to the business.",
 '''<div class="callout"><b>Quick answer:</b> To separate business and personal expenses with AI, export your transactions, give the AI your category list and a short set of your own rules, and ask it to mark every line <b>business</b>, <b>personal</b> or <b>split</b>, with a reason and no totals. Then you decide every split line, keep the receipt, and post the results in your books. The IRS says personal, living and family costs generally aren&rsquo;t deductible, and costs used both ways, like a car, must be divided.</div>

<h2>Your business and personal spending are mixed together</h2>
<p>It started small. One coffee on the wrong card. One client lunch on your personal card. A few months later, nobody can tell which charge was which, including you.</p>
<p><b>Mixed accounts turn a 10-minute monthly job into a weekend of guessing.</b></p>

<h2>And some expenses are both at once</h2>
<p>Your phone, your car, your internet and the room you work in all serve your life and your business. You know part of each is deductible. You don&rsquo;t know how much, or how to show it.</p>

<h2>What mixed expenses cost you</h2>
<ul>
<li><b>Personal costs don&rsquo;t count.</b> The IRS says personal, household and family living costs generally can&rsquo;t be deducted, because they aren&rsquo;t ordinary and necessary costs of your business. Leave one in, and your profit is too low on your return.</li>
<li><b>Mixed-use costs must be split.</b> The IRS says you must divide them between business and personal use. For a vehicle, you deduct only the business part. Deduct the whole thing and you overstate the expense.</li>
<li><b>Some rules are specific.</b> For 2025, the Schedule C instructions say you can&rsquo;t deduct the base rate of the first phone line into your home. A home office has to be used regularly and exclusively for business. Business meals are generally limited to 50%.</li>
<li><b>A bank line isn&rsquo;t proof.</b> IRS Publication 583 says proof of payment alone doesn&rsquo;t show you&rsquo;re entitled to a deduction. You need the receipt or invoice too.</li>
</ul>

<h2>Picture a month where every charge has a home</h2>
<p>You open last month&rsquo;s transactions. AI has already marked 90% of them business or personal, with a reason for each. Six lines say &ldquo;split.&rdquo; You decide those six with your receipts and mileage log, and you&rsquo;re done.</p>
<p><b>You make the judgment calls. AI does the sorting.</b></p>

<h2>The business-or-personal method, step by step</h2>
<p>These steps work in ChatGPT, Claude, Gemini or Copilot. You don&rsquo;t need to be technical. You need a transaction export and 30 minutes.</p>
<ol>
<li><b>Export one month of transactions</b> from each account the business touched, business and personal. Keep only date, description and amount. Remove account numbers, names and anything else personal; see our <a href="/ai-accounting/financial-data-safety-ai/">data safety guide</a>.</li>
<li><b>Write your house rules in three to five lines.</b> For example: &ldquo;Groceries are personal. Adobe and Zoom are business. Phone and car are split.&rdquo; AI can&rsquo;t know your business. Your rules tell it.</li>
<li><b>Run the prompt below.</b> It sorts, explains and flags. It doesn&rsquo;t total anything.</li>
<li><b>Decide every &ldquo;split&rdquo; and &ldquo;unsure&rdquo; line yourself.</b> Use a reasonable basis you can show, like a mileage log for your car or a log of business calls for your phone.</li>
<li><b>Post the results in your books.</b> Business costs paid from a personal account are usually recorded as an owner contribution. Personal costs paid from the business account are owner draws, not expenses.</li>
</ol>

<div class="callout"><b>Prompt you can copy:</b><br>&ldquo;Help me separate business and personal spending for my [type of business]. My categories are: [paste list]. My rules: [paste your 3&ndash;5 rules]. For each transaction, return date, description, amount, a label (business, personal, split or unsure), a suggested category if business, and a one-line reason. Use &lsquo;split&rsquo; for anything that may be used both ways, like a phone, car, internet or home. Use &lsquo;unsure&rsquo; when you&rsquo;d need a receipt to decide. Don&rsquo;t guess a business percentage and don&rsquo;t calculate totals. Transactions: [paste].&rdquo;</div>
<p><b>Two lines in that prompt do the heavy lifting:</b> no guessed percentages, and no totals. The percentage needs your records. The totals come from your software.</p>

<div class="callout"><b>Example (made-up data).</b> A freelance photographer runs one month of 62 transactions from her business and personal cards:<br>
Oct 3 &middot; TRADER JOE&rsquo;S &middot; $74.18 &rarr; personal &middot; &ldquo;Groceries, per your rules.&rdquo;<br>
Oct 6 &middot; ADOBE CREATIVE CLOUD &middot; $59.99 &rarr; business &middot; Software &middot; &ldquo;Listed as business in your rules.&rdquo; Paid from her personal card, so she records it as an owner contribution.<br>
Oct 9 &middot; VERIZON WIRELESS &middot; $95.00 &rarr; split &middot; &ldquo;Phone used both ways; needs your business share.&rdquo;<br>
Oct 14 &middot; SHELL OIL &middot; $48.20 &rarr; split &middot; &ldquo;Car fuel; depends on your mileage log.&rdquo;<br>
Oct 22 &middot; BLUE PLATE CAFE &middot; $63.50 &rarr; unsure &middot; &ldquo;Could be a client meal or personal; check the receipt.&rdquo;<br>
<b>Result:</b> 55 lines sorted, 5 split, 2 unsure. She checks the 7 open lines against her receipts and mileage log, then posts the month.</div>

<h2>How do you check AI&rsquo;s business vs. personal split?</h2>
<ol>
<li><b>Count the rows.</b> Every transaction you pasted should come back once.</li>
<li><b>Spot-check five &ldquo;business&rdquo; lines</b> against receipts. Each record should show the payee, amount, date, proof of payment and what it was for.</li>
<li><b>Never accept a percentage AI made up.</b> Your car share comes from your mileage log. Your phone and home office shares come from your own records.</li>
<li><b>Reconcile each account</b> in your software. See <a href="/ai-accounting/ai-bank-reconciliation/">AI bank reconciliation</a>. If it doesn&rsquo;t tie out, the month isn&rsquo;t done.</li>
</ol>

<h2>Stop the mixing at the source</h2>
<p>AI helps you clean up. It doesn&rsquo;t stop the mess from coming back. Publication 583 says to keep your business account separate from your personal checking account. <b>One business account and one business card cut the split work to a handful of lines a month.</b></p>
<p>Already mixed for months? Start with our guide to <a href="/ai-accounting/catch-up-bookkeeping-with-ai/">catching up on bookkeeping with AI</a>, then keep the routine going with <a href="/ai-accounting/ai-prompts-categorize-transactions/">AI prompts to categorize transactions</a>.</p>

<h2>Is this safe, and can AI get it wrong?</h2>
<p>AI can get it wrong, which is why it labels and you decide. Never paste Social Security numbers, full account numbers or passwords. And remember that you&rsquo;re responsible for what goes on your return, whoever or whatever sorted it.</p>
<p>Want the sorting done and checked for you every month?</p>''',
 'Let us keep business and personal apart for you. At <a href="CTAURL">Computatio</a>, AI does the sorting and an accountant reviews every account each month. Monthly Books is $500 a month.',
 [("IRS: Small business FAQs on income and expenses","https://www.irs.gov/faqs/small-business-self-employed-other-business/income-expenses/income-expenses-1"),
  ("IRS: Instructions for Schedule C (Form 1040) (2025)","https://www.irs.gov/instructions/i1040sc"),
  ("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583"),
  ("IRS: What kind of records should I keep","https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep")],
 "separate-business-personal-expenses-ai"),
article("/ai-accounting/ai-receipt-scanning/","/ai-accounting/","AI for Accounting",
 "AI Receipt Scanning: Turn Phone Photos Into Records",
 "AI receipt scanning: turn phone photos into bookkeeping records",
 "AI receipt scanning for small business: a prompt that turns receipt photos into bookkeeping rows, a made-up example, and what the IRS expects you to keep.",
 "2026-11-04",
 "There&rsquo;s a shoebox, a glovebox and a camera roll full of receipts. You meant to deal with them every week. Now it&rsquo;s been months.",
 '''<div class="callout"><b>Quick answer:</b> AI receipt scanning means taking a clear photo of each receipt and asking an AI tool to pull out the date, vendor, amount and what you bought, into rows you can match to your bank transactions. It saves typing. It doesn&rsquo;t replace the receipt: keep the image itself, legible and easy to find, because the IRS says electronic records must meet the same rules as paper ones.</div>

<h2>Your receipts are everywhere</h2>
<p>Some are paper. Some are emails. Some are photos you took and never looked at again. When you need one, you can&rsquo;t find it.</p>
<p><b>A receipt you can&rsquo;t find is a receipt you don&rsquo;t have.</b></p>

<h2>And the paper ones are fading</h2>
<p>Thermal paper receipts fade. Ink smudges in a wallet. By the time you sort them, some are blank.</p>

<h2>What missing receipts cost you</h2>
<ul>
<li><b>Your bank statement isn&rsquo;t enough.</b> IRS Publication 583 says proof of payment alone doesn&rsquo;t establish your right to a deduction. You also need documents like the receipt or invoice.</li>
<li><b>Records need specific details.</b> The IRS says your expense documents should show the payee, the amount, proof of payment, the date and a description that shows the business purpose.</li>
<li><b>Travel, gifts and car costs have stricter rules.</b> You must show the amount, time, place and business purpose. The IRS generally requires receipts for all lodging, whatever the amount, and for any other expense of $75 or more.</li>
<li><b>Records must last.</b> Publication 583 says to keep records generally for 3 years after you file, 6 years if you left out more than 25% of your gross income, and 7 years for a bad debt or worthless securities loss. Keep employment tax records at least 4 years.</li>
</ul>
<div class="callout"><b>State note.</b> States set their own time limits. California&rsquo;s Franchise Tax Board says its time to examine a return is usually 4 years from the return&rsquo;s due date or the date you filed it, and longer in some cases. Keep receipts at least as long as your state needs them too.</div>

<h2>Picture a receipt pile that never builds up</h2>
<p>You snap a photo at the register. Once a week, AI reads the new photos and gives you a tidy table. You match each row to a bank line in a few minutes. At tax time, every receipt is in one folder, named and searchable.</p>
<p><b>No shoebox. No fading paper. No hunting.</b></p>

<h2>The snap-read-match method for AI receipt scanning</h2>
<p>This works in any AI chat tool that reads images, like ChatGPT, Claude, Gemini or Copilot. Your bookkeeping software may also have its own receipt capture; the checks below apply either way.</p>
<ol>
<li><b>Snap a clear photo the same day.</b> Flat surface, good light, whole receipt in frame. On the back of a meal or travel receipt, write who you met and why, then photograph that too.</li>
<li><b>Save it in one place.</b> Use one folder per year, with a name like <code>2026-11-04_officedepot_42.17.jpg</code>. This is your record, so back it up.</li>
<li><b>Once a week, upload the week&rsquo;s photos</b> and run the prompt below. Crop out card numbers and loyalty IDs first; see our <a href="/ai-accounting/financial-data-safety-ai/">data safety guide</a>.</li>
<li><b>Match each row to your bank or card transaction</b>, then post the category in your books. Our <a href="/ai-accounting/ai-prompts-categorize-transactions/">categorization prompts</a> help with that step.</li>
<li><b>Flag anything that didn&rsquo;t match.</b> A receipt with no bank line, or a bank line with no receipt, is your to-do list.</li>
</ol>

<div class="callout"><b>Prompt you can copy:</b><br>&ldquo;Read these receipt images. For each one, return a table row with: file name, date, vendor, total, tax shown, payment method (last 4 digits only, if shown), and a short list of items. If any field is blurry, cut off or missing, write &lsquo;UNCLEAR&rsquo; instead of guessing. Don&rsquo;t pick tax categories and don&rsquo;t add up totals. After the table, list every receipt with an UNCLEAR field.&rdquo;</div>
<p><b>&ldquo;Write UNCLEAR instead of guessing&rdquo; is the most important line.</b> AI will otherwise fill a smudged number with something that looks right.</p>

<div class="callout"><b>Example (made-up data).</b> A home-repair contractor uploads 5 photos from one week:<br>
2026-11-02_homedepot.jpg &middot; Nov 2 &middot; Home Depot &middot; $186.43 &middot; tax $15.12 &middot; Visa 4411 &middot; lumber, screws<br>
2026-11-03_shell.jpg &middot; Nov 3 &middot; Shell &middot; $61.05 &middot; tax UNCLEAR &middot; Visa 4411 &middot; fuel<br>
2026-11-04_cafe.jpg &middot; Nov 4 &middot; Corner Cafe &middot; $38.90 &middot; tax $3.10 &middot; cash &middot; 2 lunches<br>
2026-11-05_ferguson.jpg &middot; Nov 5 &middot; Ferguson &middot; UNCLEAR &middot; &mdash; &middot; Visa 4411 &middot; pipe fittings<br>
2026-11-06_motel.jpg &middot; Nov 6 &middot; Valley Inn &middot; $129.00 &middot; tax $13.55 &middot; Visa 4411 &middot; 1 night<br>
<b>What he does next:</b> He reads the Ferguson total from the paper receipt ($94.30) and fixes the row. He matches 4 rows to his card statement. The cash lunch has a note on the back naming the client and the job, so he keeps the photo of both sides. The motel receipt stays on file: lodging always needs one.</div>

<h2>How do you check AI receipt scanning results?</h2>
<ol>
<li><b>Count photos in, rows out.</b> Five photos, five rows.</li>
<li><b>Check every UNCLEAR field</b> against the original receipt, then fix it by hand.</li>
<li><b>Tie each total to a bank or card line.</b> If the amounts differ, the receipt or the posting is wrong. Find out which.</li>
<li><b>Open the image, not just the table.</b> The table is a summary. The image is the record.</li>
<li><b><a href="/ai-accounting/ai-bank-reconciliation/">Reconcile the account</a></b> at month-end. If your software doesn&rsquo;t tie out, the month isn&rsquo;t done.</li>
</ol>

<h2>Can you throw away the paper receipt?</h2>
<p>Sometimes, but be careful. The IRS rule for electronic storage, Revenue Procedure 97-22, allows scanned images if they&rsquo;re highly legible, indexed so you can find them, and kept with controls that protect their accuracy. It lets you destroy the paper only after you&rsquo;ve tested that your electronic copies meet those rules and you have a process to keep meeting them. <b>If a photo isn&rsquo;t sharp enough to read every number, keep the paper.</b></p>

<h2>What AI receipt scanning can&rsquo;t do</h2>
<p>It can&rsquo;t tell whether an expense was for business; you can. It can&rsquo;t apply tax limits like the general 50% limit on business meals; your books and your return do that. And it can&rsquo;t take responsibility for your return. That stays with you.</p>
<p>For the full routine, see <a href="/ai-accounting/how-to-use-ai-for-bookkeeping/">how to use AI for bookkeeping</a>. Or hand the whole pile to us:</p>''',
 'Send us the photos and we&rsquo;ll do the rest. At <a href="CTAURL">Computatio</a>, AI reads and matches your receipts, and an accountant reviews every account each month. Monthly Books is $500 a month.',
 [("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583"),
  ("IRS: What kind of records should I keep","https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep"),
  ("IRS: Instructions for Form 2106 (2025), Recordkeeping","https://www.irs.gov/instructions/i2106"),
  ("IRS: Revenue Procedure 97-22, electronic storage of records","https://www.irs.gov/pub/irs-tege/rp-97-22.pdf"),
  ("California FTB: Keeping your tax records","https://www.ftb.ca.gov/file/after-you-file/keeping-your-tax-records.html")],
 "ai-receipt-scanning"),
article("/ai-accounting/google-sheets-canvas-cash-flow-planner/","/ai-accounting/","AI for Accounting",
 "Google Sheets canvas: build a cash flow what-if tool",
 "Google Sheets canvas: build a cash flow what-if tool",
 "Use Google Sheets canvas to turn a 13-week cash flow sheet into a what-if tool with sliders, then check it against your reconciled bank balance.",
 "2026-11-05",
 "A client says they&rsquo;ll pay &ldquo;next month.&rdquo; Sales feel slower. A tax payment is due in January. You want to know one thing: will there be enough in the bank?",
 '''<div class="callout"><b>Quick answer:</b> as of November 5, 2026, Gemini in Google Sheets can turn a sheet into an interactive mini-app called a <b>canvas</b>. Open your cash flow sheet and choose <b>Insert &gt; Create a canvas</b>, then ask for sliders on sales, costs and payment timing. Google lists it for Google AI Pro and Ultra, Workspace Business and Enterprise Standard and Plus, and Google AI Pro for Education, in English, on the web. <b>Start from your reconciled bank balance, and check that the canvas&rsquo;s base case matches the sheet.</b></div>

<div class="gate" id="template">
<p class="gate-tag">Free template</p>
<h2>The 13-week cash flow sheet this guide uses</h2>
<p>A ready-made Google Sheet: your numbers go in the blue cells, every total is a formula, weeks that run low are flagged, and a built-in check confirms the 13 weeks add up. The example numbers are made up; you replace them with yours.</p>
<form class="gate-form" action="https://formspree.io/f/myekaldp" method="POST">
<input type="hidden" name="_subject" value="BookByte: 13-week cash flow template">
<input type="hidden" name="source" value="bookbyte cash flow template">
<label for="tpl-email">Your email</label>
<div class="gate-row"><input id="tpl-email" type="email" name="email" required autocomplete="email" placeholder="you@business.com"><button type="submit">Get the template</button></div>
<label class="gate-check"><input type="checkbox" name="newsletter" value="yes"> Also send me Computatio&rsquo;s occasional bookkeeping tips (optional)</label>
<p class="gate-fine">Your link appears right here once you submit. We only email you if you tick the box, and you can ask us to delete your address anytime. See our <a href="/privacy/">privacy policy</a>.</p>
</form>
<div class="gate-done" hidden>
<p><b>Your template is ready.</b> Click below and Google will make your own copy in your Drive.</p>
<p><a class="gate-btn" href="https://docs.google.com/spreadsheets/d/1OIZtlGhlFjDiZveyY3-qLRgf49LUe6qs323MVRW89pI/copy" target="_blank" rel="noopener">Make my copy of the template</a></p>
</div>
<script>
(function(){var w=document.currentScript.parentNode,f=w.querySelector("form"),d=w.querySelector(".gate-done");
f.addEventListener("submit",function(e){e.preventDefault();var b=f.querySelector("button");b.disabled=true;b.textContent="Sending...";
fetch(f.action,{method:"POST",body:new FormData(f),headers:{Accept:"application/json"}}).then(function(r){if(!r.ok)throw 0;
f.hidden=true;d.hidden=false;if(window.goatcounter&&goatcounter.count)goatcounter.count({path:"template-signup-cash-flow",title:"Cash flow template signup",event:true});})
.catch(function(){b.disabled=false;b.textContent="Get the template";alert("Something went wrong. Please try again.");});});})();
</script>
</div>

<h2>You&rsquo;re guessing at next month&rsquo;s bank balance</h2>
<p>Your profit and loss shows what happened. It doesn&rsquo;t show when cash will land or leave. Income can look fine while the account runs thin, because a client pays late or a big bill hits in the same week.</p>
<p><b>Profit is not cash.</b> A cash flow forecast fills that gap, week by week.</p>

<h2>And every &ldquo;what if&rdquo; means rebuilding the spreadsheet</h2>
<p>What if sales drop 20%? What if the big client pays six weeks late? In a normal sheet, you change cells, copy tabs, and lose track of which version is which. Most owners stop after one try.</p>

<h2>What it costs to fly blind</h2>
<ul>
<li><b>Tax dates don&rsquo;t move.</b> The fourth IRS estimated tax payment for 2026 is due January 15, 2027. California&rsquo;s fourth payment, 30% of the year&rsquo;s required amount, is due the same day.</li>
<li><b>Short weeks surprise you.</b> You find out the account is low when a payment bounces, not when you could still plan around it.</li>
<li><b>Bad starting numbers spread.</b> A forecast built on an unreconciled balance is wrong in every week after the first.</li>
</ul>

<h2>Picture this instead</h2>
<p>One tab holds 13 weeks of cash in and out, starting from the balance you reconciled. Next to it, a canvas with three sliders. You drag &ldquo;client pays late&rdquo; to six weeks and see the lowest week turn yellow. <b>You decide what to delay or chase while there&rsquo;s still time.</b></p>

<h2>What is Google Sheets canvas?</h2>
<p>Google announced Sheets canvas on August 13, 2026. Gemini builds a custom layout, such as a dashboard or a scenario model, on top of one tab of your data. Google calls it read-write: <b>if you have edit access, changes you make in the canvas change the sheet</b>, and changes in the sheet show in the canvas. Google&rsquo;s help page says access to a canvas is the same as access to the sheet. A Google Workspace post from September 10 lists a financial scenario model, where you adjust key assumptions and see the effect, as one of its examples.</p>
<p><b>Who gets it:</b> Google AI Pro and Ultra personal plans; Workspace Business and Enterprise Standard and Plus; and Google AI Pro for Education. Google&rsquo;s help page also says personal accounts may be able to use it up to 3 times a month. It&rsquo;s English only and not in the Sheets mobile app.</p>

<h2>The 13-week method for a Google Sheets canvas cash flow tool</h2>
<ol>
<li><b>Reconcile first.</b> <a href="/ai-accounting/ai-bank-reconciliation/">Reconcile your business bank account</a> through the last statement. That ending balance is your opening cash. Not the bank app&rsquo;s number today, and not a guess.</li>
<li><b>Build one tab, or start from <a href="#template">our free template</a>.</b> Canvas reads one tab, so put everything there: a row of assumptions at the top (weekly sales, weekly costs, sales change %, weeks the big client is late), then 13 rows, one per week, with cash in, cash out and ending balance as formulas. Add fixed items on their dates: rent, loan payments, and the January 15 estimated tax payments. If your forecast is in Excel, use File &gt; Save as Google Sheets first.</li>
<li><b>Work on a copy.</b> Because the canvas writes to the sheet, make a copy of the file to experiment in. Keep the original as your base case.</li>
<li><b>Open canvas.</b> Choose <b>Insert &gt; Create a canvas</b>. Google&rsquo;s help page also lists Tools &gt; Create canvas and the Canvas menu in the bottom bar.</li>
<li><b>Paste the prompt below,</b> then refine it with follow-up prompts.</li>
</ol>

<div class="callout"><b>Prompt to copy:</b><br>
Build a cash flow what-if tool from this tab. Show a slider for &ldquo;Sales change %&rdquo; (&minus;50 to +20), a slider for &ldquo;Weekly costs&rdquo;, and a slider for &ldquo;Weeks the big client pays late&rdquo; (0 to 8). The sliders should change only the assumption cells at the top. Do not change any weekly rows or formulas. Show a line chart of ending cash for all 13 weeks, the lowest week and its balance, and color any week below $5,000 yellow and below $0 red. Show the base-case numbers next to the scenario so I can compare.</div>

<p>Don&rsquo;t put account numbers, client names or anything sensitive in the sheet or the prompt. Use labels like &ldquo;Client A.&rdquo; Our <a href="/ai-accounting/financial-data-safety-ai/">guide to keeping financial data safe with AI</a> covers the rest.</p>

<div class="callout"><b>Example (made-up data).</b> A one-person agency starts the week of November 9 with $9,200, the reconciled October 31 balance. Base case: $3,800 a week in, $3,300 a week out, rent of $1,800 in weeks 4, 8 and 13, a $6,000 client payment in week 3, and $4,700 of estimated tax in week 10 (the week of January 15).<br>
<b>Base case:</b> lowest week is week 1 at $9,700; week 13 ends at $11,600.<br>
<b>Client pays 6 weeks late:</b> lowest week drops to $9,400 in week 4; week 13 still ends at $11,600.<br>
<b>Late client and sales down 20%:</b> week 8 falls to $3,520 and week 13 ends at $1,720.<br>
<b>What the owner does next:</b> she sends the client a reminder now, moves a planned equipment purchase out of December, and keeps the January tax money in a separate savings account.</div>

<h2>How to check the canvas before you trust it</h2>
<ol>
<li><b>Set every slider to zero change.</b> The canvas&rsquo;s numbers must equal the sheet&rsquo;s base case, week by week. Click <b>View data</b> to see the rows behind it.</li>
<li><b>Tie the opening balance</b> to your last bank reconciliation. If they differ, fix the sheet, not the canvas.</li>
<li><b>Recalculate one week by hand.</b> Opening cash plus cash in minus cash out should equal the ending balance shown.</li>
<li><b>Check the sheet after you play.</b> Open the tab and confirm only the assumption cells changed. If a formula was overwritten, undo it or go back to your original.</li>
<li><b>Each month, compare the forecast to actuals</b> from your <a href="/ai-accounting/read-profit-and-loss-with-ai/">profit and loss</a> and bank statement. Adjust the assumptions that were wrong.</li>
</ol>

<h2>What Google Sheets canvas can&rsquo;t do for your cash flow</h2>
<p>Google&rsquo;s help page says not to rely on Gemini features for financial or other professional advice, so review what it builds. A forecast is a planning tool, not a promise: it&rsquo;s only as good as the assumptions you type in. It doesn&rsquo;t replace reconciling, keeping receipts, or making your tax payments on time. Canvas also won&rsquo;t open if downloading, copying or printing is turned off for the file, and the source data must stay under 1 million cells.</p>
<p>You don&rsquo;t need formula skills beyond simple addition to start. If the sheet itself is the hard part, see <a href="/ai-accounting/ai-excel-google-sheets-bookkeeping/">AI for Excel and Google Sheets bookkeeping</a> and our <a href="/estimated-taxes/quarterly-estimated-taxes-california/">estimated tax guide</a> for the payment amounts.</p>
<p>A forecast is only as good as the books under it. Want those handled?</p>''',
 'Want books you can forecast from? At <a href="CTAURL">Computatio</a>, AI does the first pass and an accountant reviews and reconciles every account each month, so your opening balance is one you can trust. Monthly Books is $500 a month.',
 [("Google: Build mini-apps with Gemini in Google Sheets (Aug 13, 2026)","https://blog.google/products-and-platforms/products/workspace/sheets-canvas-for-google-sheets-spreadsheets/"),
  ("Google Docs Editors Help: Create a Sheets canvas","https://support.google.com/docs/answer/17035851?hl=en"),
  ("Google Workspace: 6 mini-apps you can create with Sheets canvas (Sep 10, 2026)","https://workspace.google.com/blog/product-announcements/turn-your-data-into-action-6-mini-apps-you-can-create-with-sheets-canvas"),
  ("IRS: 2026 Form 1040-ES, Estimated Tax for Individuals","https://www.irs.gov/pub/irs-pdf/f1040es.pdf"),
  ("California FTB: 2026 Instructions for Form 540-ES","https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.html")],
 "google-sheets-canvas-cash-flow-planner"),
article("/ai-accounting/financial-data-safety-ai/","/ai-accounting/","AI for Accounting",
 "How to Keep Your Financial Data Safe When Using AI",
 "How to keep your financial data safe when you use AI",
 "Keep financial data safe when you use AI for bookkeeping: what to strip out, a redaction prompt, a made-up example, and the IRS and FTC steps that matter.",
 "2026-11-06",
 "You want AI to sort your transactions. But the export has your account number, your clients&rsquo; names and maybe a Social Security number. You&rsquo;re not sure what&rsquo;s safe to paste.",
 '''<div class="callout"><b>Quick answer:</b> to keep financial data safe when you use AI, share only what the task needs. Strip out Social Security numbers, full account and card numbers, passwords and login codes before you upload anything. Replace names with labels like &ldquo;Client A.&rdquo; Turn on multi-factor authentication for your AI, bank and tax accounts, and keep the original files in your own records, not in a chat.</div>

<h2>You don&rsquo;t know what the AI keeps</h2>
<p>A bank export looks harmless. It isn&rsquo;t. It can hold full account numbers, payee names, client names and notes you typed years ago.</p>
<p><b>Once you paste it into a chat, you&rsquo;ve handed it to another company&rsquo;s system.</b> Whether it&rsquo;s stored, reviewed or used to improve the tool depends on that tool&rsquo;s settings and your plan.</p>

<h2>And scammers know you&rsquo;re busy with your books</h2>
<p>Tax season brings fake &ldquo;IRS&rdquo; emails and texts. A rushed owner who just uploaded a stack of documents is an easy target for a message that says &ldquo;verify your account.&rdquo;</p>

<h2>What a slip can cost you</h2>
<ul>
<li><b>Identity theft is slow to undo.</b> A stolen Social Security number can be used to file a fake return in your name. Fixing that means reports, affidavits and letters, while your real refund or account waits.</li>
<li><b>Client data isn&rsquo;t only yours.</b> The FTC tells businesses to use Social Security numbers only for required and lawful purposes, and not to keep card numbers and expiration dates without an essential business need.</li>
<li><b>Fake messages look real.</b> The IRS says a letter or notice is the first way it contacts you. It doesn&rsquo;t make initial contact by email or social media, and it sends texts only with your permission.</li>
</ul>

<h2>Picture this instead</h2>
<p>You keep one clean working file for AI: dates, amounts, vendor names and categories. No account numbers. No client names. No IDs. <b>If that file leaked tomorrow, it wouldn&rsquo;t open a single account.</b> You get the time savings, and your originals stay locked in your own records.</p>

<h2>The share-the-minimum method for AI and financial data</h2>
<p>This works with any AI chat tool. It follows the FTC&rsquo;s five principles for protecting personal information: take stock, scale down, lock it, pitch it, and plan ahead.</p>
<ol>
<li><b>Take stock.</b> Before you upload, open the file and look. List what&rsquo;s in it: account numbers, names, addresses, tax IDs, notes.</li>
<li><b>Scale down.</b> Delete every column the task doesn&rsquo;t need. To categorize transactions, the AI needs the date, description and amount. It doesn&rsquo;t need your account number or balance.</li>
<li><b>Swap names for labels.</b> Replace client and employee names with &ldquo;Client A,&rdquo; &ldquo;Contractor B.&rdquo; Keep the key that maps labels to names in your own files.</li>
<li><b>Check the tool&rsquo;s settings.</b> Find out whether chats are saved, and whether you can turn off use of your chats for training. Business plans often have different terms than free ones. Read them on the vendor&rsquo;s own site.</li>
<li><b>Lock your accounts.</b> The IRS recommends strong, unique passwords for each account and multi-factor authentication wherever it&rsquo;s offered. Do that for your AI tool, your email, your bank and your bookkeeping software.</li>
<li><b>Pitch it.</b> Delete old chats and uploads you no longer need. Keep the real records in your bookkeeping system, where they belong.</li>
</ol>

<div class="callout"><b>Prompt to copy (run it on a file you&rsquo;ve already trimmed):</b><br>
&ldquo;Before you do anything else, scan this data for sensitive details: Social Security or tax ID numbers, full bank or card numbers (more than the last 4 digits), routing numbers, passwords, login codes, home addresses, birth dates and personal names. List each one you find by row. Don&rsquo;t repeat the full value; show only the last 4 characters. Then stop and wait. Don&rsquo;t categorize or summarize anything until I confirm the data is clean.&rdquo;</div>
<p><b>This is a second check, not the first.</b> The safest data is the data you deleted before you uploaded it.</p>

<div class="callout"><b>Example (made-up data).</b> A freelance designer exports 3 months of bank transactions to categorize. The raw file has 7 columns: date, description, amount, balance, account number, check number and memo.<br>
<b>Step 1:</b> She deletes balance, account number and check number. Four columns left.<br>
<b>Step 2:</b> The memo column has &ldquo;Invoice 1042 &ndash; Maria Lopez&rdquo; and &ldquo;Rent &ndash; 418 Elm St.&rdquo; She replaces the names with &ldquo;Client A&rdquo; and deletes the address.<br>
<b>Step 3:</b> She runs the scan prompt. The AI flags one row: a Zelle description that includes a phone number ending in 5521. She deletes it from the description.<br>
<b>Step 4:</b> Now she runs her <a href="/ai-accounting/ai-prompts-categorize-transactions/">categorization prompt</a> on the clean file and posts the results in her books.</div>

<h2>What should you never paste into AI?</h2>
<ul>
<li><b>Social Security numbers, ITINs and EINs</b> (yours, your family&rsquo;s or anyone you pay).</li>
<li><b>Full bank, card and routing numbers.</b> The last 4 digits are enough to tell accounts apart.</li>
<li><b>Passwords, PINs and one-time login codes.</b> No AI task needs them.</li>
<li><b>Your IRS Identity Protection PIN.</b> Treat it like a password.</li>
<li><b>Whole tax returns and W-2s.</b> If you need help with one line, type the line, not the form.</li>
<li><b>Receipt photos with card numbers showing.</b> Crop them first, as our <a href="/ai-accounting/ai-receipt-scanning/">receipt scanning guide</a> shows.</li>
</ul>

<h2>How to keep your financial data safe beyond the chat</h2>
<ol>
<li><b>Get an IRS Identity Protection PIN.</b> It&rsquo;s a six-digit number that stops anyone else from filing a federal return with your Social Security number. Anyone with an SSN or ITIN who can verify their identity can get one through their IRS online account. It&rsquo;s good for one calendar year, and a new one is issued each year.</li>
<li><b>Encrypt files you keep.</b> The IRS suggests encrypting tax records stored on your computer and running security software with automatic updates.</li>
<li><b>Don&rsquo;t email sensitive files unprotected.</b> The FTC warns against sending sensitive information through regular, unencrypted email.</li>
<li><b>Vet anyone you hand your books to.</b> The FTC tells businesses to check a provider&rsquo;s security practices before outsourcing, and to put security expectations in writing. That applies to AI apps and bookkeepers alike.</li>
<li><b>Ignore &ldquo;verify your account&rdquo; messages.</b> Go to the site yourself instead of clicking a link.</li>
</ol>

<div class="callout"><b>State note.</b> States run their own identity theft processes. In California, the Franchise Tax Board takes reports online, by phone at 916-845-7088, or by mail or fax with its Identity Theft Affidavit, Form FTB 3552. Report to the FTC at IdentityTheft.gov and to the IRS as well.</div>

<h2>Can AI still help if you remove all that?</h2>
<p>Yes. Categorizing, spotting duplicates, matching receipts and drafting reports work fine with dates, amounts and vendor names. <b>AI almost never needs the details that make data dangerous.</b> You also don&rsquo;t need to be technical: deleting columns in a spreadsheet is the whole skill.</p>
<p>What AI can&rsquo;t do is take responsibility for your records. You still <a href="/ai-accounting/ai-bank-reconciliation/">reconcile every account</a>, keep your receipts, and own your tax return. For the full routine, see <a href="/ai-accounting/how-to-use-ai-for-bookkeeping/">how to use AI for bookkeeping</a> and <a href="/ai-accounting/can-ai-do-your-accounting/">what AI gets right and wrong</a>.</p>
<p>Rather not trim files every month? We can handle that for you.</p>''',
 'Want the time savings without the data handling? At <a href="CTAURL">Computatio</a>, AI does the first pass on your books and an accountant reviews every account each month. Monthly Books is $500 a month.',
 [("FTC: Protecting Personal Information, A Guide for Business","https://www.ftc.gov/business-guidance/resources/protecting-personal-information-guide-business"),
  ("IRS: Taxes. Security. Together.","https://www.irs.gov/individuals/taxes-security-together"),
  ("IRS: Get an identity protection PIN","https://www.irs.gov/identity-theft-fraud-scams/get-an-identity-protection-pin"),
  ("IRS: Ways to tell if the IRS is reaching out or if it&rsquo;s a scammer","https://www.irs.gov/newsroom/ways-to-tell-if-the-irs-is-reaching-out-or-if-its-a-scammer"),
  ("California FTB: Identity theft","https://www.ftb.ca.gov/help/scams/identity-theft.html")],
 "financial-data-safety-ai"),
article("/ai-accounting/chart-of-accounts-with-ai/","/ai-accounting/","AI for Accounting",
 "Chart of Accounts With AI: Build Yours (Free Template)",
 "Chart of accounts with AI: build yours (free template)",
 "Build a small-business chart of accounts with AI: a free template mapped to Schedule C, a copy-paste prompt, a made-up example and how to check it.",
 "2026-11-09",
 "Your software came with 80 accounts you never asked for. Half your spending lands in &ldquo;Miscellaneous,&rdquo; and you&rsquo;re not sure which account a new charge belongs in.",
 '''<div class="callout"><b>Quick answer:</b> A chart of accounts is the list of buckets your books sort every dollar into: assets, liabilities, equity, income and expenses. To build one with AI, give it your business type and how you get paid, and ask for a short list of accounts with a number, a type and a one-line description, with each expense account tied to a Schedule C line. Then you trim it, check it against the 2025 Schedule C, and load it into your software. Keep it short: about 20 to 35 accounts covers most one-person businesses.</div>

<h2>Your chart of accounts is a junk drawer</h2>
<p>Some accounts you never use. Some overlap, like &ldquo;Software,&rdquo; &ldquo;Subscriptions&rdquo; and &ldquo;Dues.&rdquo; And one account, &ldquo;Other,&rdquo; holds a third of your spending.</p>
<p><b>When the buckets are wrong, every report built on them is wrong too.</b></p>

<h2>And tax time means sorting it all again</h2>
<p>Your accounts don&rsquo;t match the lines on your tax return. So each spring, you or someone you pay re-sorts a year of expenses by hand to fit Schedule C.</p>

<h2>What a messy chart of accounts costs you</h2>
<ul>
<li><b>Some lines have their own rules.</b> The 2025 Schedule C instructions say most business meals are only 50% deductible, and meals go on line 24b, apart from travel on line 24a. Lump them into &ldquo;Travel&rdquo; and the limit gets missed.</li>
<li><b>Some costs aren&rsquo;t deductible at all.</b> The same instructions say you can&rsquo;t deduct the base rate of the first phone line into your home. A vague &ldquo;Utilities&rdquo; account hides that.</li>
<li><b>&ldquo;Other&rdquo; still needs detail.</b> For 2025, other expenses are listed in Part V (line 48) and carried to line 27b. A big catch-all account means itemizing it later anyway.</li>
<li><b>Your records stay around.</b> The IRS says to keep most records at least 3 years, and employment tax records at least 4. A clear chart makes old records readable when you need them.</li>
</ul>

<h2>Picture books that sort themselves into your tax return</h2>
<p>Every expense account points to one Schedule C line. At year-end you run a profit and loss report, and it already reads like your return. Nothing is labeled &ldquo;Other&rdquo; without a reason.</p>
<p><b>You spend tax season checking numbers, not re-sorting them.</b></p>

<h2>Free chart of accounts template for a small business</h2>
<p>Start here and delete what you don&rsquo;t use. The numbering is a common pattern, not a rule: 1000s assets, 2000s liabilities, 3000s equity, 4000s income, 5000s cost of goods, 6000s expenses. Line numbers are from the 2025 Schedule C.</p>
<table>
<tr><th>#</th><th>Account</th><th>Type</th><th>Schedule C line</th></tr>
<tr><td>1000</td><td>Business checking</td><td>Asset</td><td>&mdash;</td></tr>
<tr><td>1200</td><td>Accounts receivable</td><td>Asset</td><td>&mdash;</td></tr>
<tr><td>2000</td><td>Business credit card</td><td>Liability</td><td>&mdash;</td></tr>
<tr><td>2200</td><td>Sales tax payable (if you collect it)</td><td>Liability</td><td>&mdash;</td></tr>
<tr><td>3000</td><td>Owner contributions</td><td>Equity</td><td>&mdash;</td></tr>
<tr><td>3100</td><td>Owner draws</td><td>Equity</td><td>&mdash;</td></tr>
<tr><td>4000</td><td>Sales or service income</td><td>Income</td><td>1</td></tr>
<tr><td>5000</td><td>Cost of goods sold (product sellers)</td><td>Cost of goods</td><td>Part III, to line 4</td></tr>
<tr><td>6000</td><td>Advertising</td><td>Expense</td><td>8</td></tr>
<tr><td>6100</td><td>Car and truck expenses</td><td>Expense</td><td>9</td></tr>
<tr><td>6150</td><td>Commissions and fees</td><td>Expense</td><td>10</td></tr>
<tr><td>6200</td><td>Contract labor</td><td>Expense</td><td>11</td></tr>
<tr><td>6300</td><td>Insurance (other than health)</td><td>Expense</td><td>15</td></tr>
<tr><td>6400</td><td>Legal and professional services</td><td>Expense</td><td>17</td></tr>
<tr><td>6500</td><td>Office expense</td><td>Expense</td><td>18</td></tr>
<tr><td>6550</td><td>Rent: other business property</td><td>Expense</td><td>20b</td></tr>
<tr><td>6600</td><td>Supplies</td><td>Expense</td><td>22</td></tr>
<tr><td>6650</td><td>Taxes and licenses</td><td>Expense</td><td>23</td></tr>
<tr><td>6700</td><td>Travel</td><td>Expense</td><td>24a</td></tr>
<tr><td>6750</td><td>Business meals</td><td>Expense</td><td>24b</td></tr>
<tr><td>6800</td><td>Utilities</td><td>Expense</td><td>25</td></tr>
<tr><td>6900</td><td>Software and subscriptions</td><td>Expense</td><td>Part V, to 27b</td></tr>
<tr><td>6950</td><td>Education and training</td><td>Expense</td><td>Part V, to 27b</td></tr>
</table>
<p>Owner draws and contributions are not income or expenses. They track money moving between you and the business. Home office costs usually aren&rsquo;t a chart account; they&rsquo;re figured separately and go on line 30.</p>

<div class="callout"><b>State note.</b> In California, the CDTFA says you need a seller&rsquo;s permit (there&rsquo;s no fee) if you sell or lease goods that would normally be subject to sales tax, and you must report and pay that tax. If that&rsquo;s you, keep a &ldquo;Sales tax payable&rdquo; account so the tax you collect isn&rsquo;t mixed into your sales. Other states have their own rules; check your state&rsquo;s tax agency.</div>

<h2>How to build a chart of accounts with AI: the 4-step method</h2>
<p>This works in ChatGPT, Claude, Gemini or Copilot. You don&rsquo;t need to be technical, and you don&rsquo;t need to share any bank data to do it.</p>
<ol>
<li><b>Describe your business in three lines.</b> What you sell, how customers pay you, and your five biggest costs. No names or account numbers; see our <a href="/ai-accounting/financial-data-safety-ai/">data safety guide</a>.</li>
<li><b>Run the prompt below.</b> It asks for a short list, each account tied to a tax line, with a reason.</li>
<li><b>Trim and rename.</b> Delete accounts you won&rsquo;t use this year. Merge any two you can&rsquo;t tell apart. Use the plain names you&rsquo;d search for.</li>
<li><b>Load it and test it.</b> Enter the accounts in your software, then sort one month of transactions into them with our <a href="/ai-accounting/ai-prompts-categorize-transactions/">AI prompts to categorize transactions</a>. Any charge with no clear home means a missing account or a fuzzy description.</li>
</ol>

<div class="callout"><b>Prompt you can copy:</b><br>&ldquo;Build a chart of accounts for a sole proprietor who [what you do]. Customers pay by [methods]. Main costs: [list]. I [do / don&rsquo;t] sell physical products and [do / don&rsquo;t] collect sales tax. Return a table with account number, account name, type (asset, liability, equity, income, cost of goods, expense), a one-line description of what goes in it, and the 2025 Schedule C line each income and expense account rolls up to. Keep it under 35 accounts. Keep meals separate from travel. Don&rsquo;t include accounts I didn&rsquo;t describe a need for, and flag any line you&rsquo;re unsure about instead of guessing.&rdquo;</div>

<div class="callout"><b>Example (made-up data).</b> A freelance web designer runs the prompt. She&rsquo;s paid by bank transfer and card through an online invoicing tool. Her main costs are software, a coworking desk, contractors and a laptop.<br>
AI returns 24 accounts. Three come back flagged: &ldquo;Laptop: expense or equipment? Depends on cost and how you handle depreciation; ask your tax preparer.&rdquo; &ldquo;Coworking desk: rent (20b) or office expense (18)?&rdquo; &ldquo;Card processing fees: confirm line 10.&rdquo;<br>
<b>Result:</b> She deletes four accounts she&rsquo;ll never use, settles the three flags with her tax preparer, and loads 20 accounts.</div>

<h2>How do you check an AI chart of accounts?</h2>
<ol>
<li><b>Check every Schedule C line</b> against the 2025 form. A line number AI got wrong will follow you all year.</li>
<li><b>Look for the balance sheet.</b> You need at least one bank account, any credit cards, and owner draws and contributions. Without them, you can&rsquo;t reconcile; see <a href="/ai-accounting/ai-bank-reconciliation/">AI bank reconciliation</a>.</li>
<li><b>Keep &ldquo;Other&rdquo; small.</b> If one account would hold more than a few percent of your spending, give it a real name.</li>
</ol>

<h2>Limits: what AI can&rsquo;t decide for you</h2>
<p>AI doesn&rsquo;t know your facts. Whether a laptop is depreciated, whether a car cost is business, or how much of your phone is business use all depend on your records. IRS Publication 583 says you can use any recordkeeping system that clearly shows your income and expenses, and notes that double-entry bookkeeping has built-in checks. <b>A good chart is the start; reconciling every month keeps it honest.</b></p>
<p>New to all this? Read <a href="/bookkeeping/do-your-own-bookkeeping/">how to do your own bookkeeping</a> and <a href="/ai-accounting/separate-business-personal-expenses-ai/">how to separate business and personal expenses with AI</a>. Want the chart built and kept clean for you?</p>''',
 'Let us set up your chart of accounts and keep it clean. At <a href="CTAURL">Computatio</a>, AI does the monthly bookkeeping and an accountant reviews every account. Monthly Books is $500 a month.',
 [("IRS: Instructions for Schedule C (Form 1040) (2025)","https://www.irs.gov/instructions/i1040sc"),
  ("IRS: Schedule C (Form 1040) 2025","https://www.irs.gov/pub/irs-prior/f1040sc--2025.pdf"),
  ("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583"),
  ("IRS: How long should I keep records?","https://www.irs.gov/businesses/small-businesses-self-employed/how-long-should-i-keep-records"),
  ("CDTFA: Obtaining a seller's permit","https://cdtfa.ca.gov/taxes-and-fees/faqseller.htm")],
 "chart-of-accounts-with-ai"),
article("/ai-accounting/quickbooks-chatgpt-claude-invoices/","/ai-accounting/","AI for Accounting",
 "QuickBooks in ChatGPT or Claude: check invoices first",
 "QuickBooks in ChatGPT or Claude: check invoices first",
 "How to connect QuickBooks to ChatGPT or Claude, draft an invoice from a chat, and check it in QuickBooks before it goes to your customer.",
 "2026-11-10",
 "You finish a job, open ChatGPT or Claude, and type &ldquo;invoice Acme for the logo work.&rdquo; Seconds later there&rsquo;s an invoice. It feels like magic, until you wonder what it just wrote into your books.",
 '''<div class="callout"><b>Quick answer:</b> as of November 10, 2026, Intuit says invoicing through QuickBooks in ChatGPT and Claude is generally available, for US QuickBooks customers on Simple Start through Advanced. The connectors themselves are still labeled beta. <b>An invoice the chatbot creates is a real invoice in QuickBooks right away.</b> Open it in QuickBooks and check the customer, items, amounts, tax, terms and due date before you send it.</div>

<h2>You typed a sentence, and now there&rsquo;s an invoice in your books</h2>
<p>Intuit&rsquo;s Claude help page says every invoice Claude creates lands in QuickBooks right away. There is no draft folder in the chat. The record exists the moment it&rsquo;s made.</p>
<p><b>The chat is the shortcut. QuickBooks is still the record.</b></p>

<h2>And you can&rsquo;t see what it guessed</h2>
<p>A chatbot fills gaps. If two customers have similar names, it may pick the wrong one. If you said &ldquo;the usual rate,&rdquo; it has to decide what that means. If you didn&rsquo;t give a due date, it uses something. None of that is obvious from a one-line reply in the chat window.</p>

<h2>What a wrong invoice costs you</h2>
<ul>
<li><b>Wrong numbers in your reports.</b> An invoice adds to what customers owe you. A wrong amount or a duplicate inflates your income and receivables until someone finds it.</li>
<li><b>An awkward customer email.</b> A wrong name, rate or due date that reaches the customer has to be voided and explained.</li>
<li><b>Weak backup for your return.</b> The IRS lists invoices among the documents that support your gross receipts. An invoice that doesn&rsquo;t match the work is poor support.</li>
<li><b>Records you must keep.</b> The IRS says to keep supporting records until the period of limitations ends, generally 3 years after you file, and longer in some cases.</li>
</ul>

<h2>Picture invoicing in two minutes</h2>
<p>You finish a job and ask the chatbot for the invoice. You open the link in QuickBooks, compare it to your estimate, fix one line, and send. At month-end, your open invoices match what customers really owe.</p>
<p><b>The AI does the typing. You keep the judgment.</b></p>

<h2>Who can use QuickBooks in ChatGPT or Claude?</h2>
<table>
<tr><th></th><th>Claude connector</th><th>ChatGPT plugin</th></tr>
<tr><td>QuickBooks plans</td><td colspan="2">Simple Start through Advanced, per Intuit&rsquo;s fall 2026 release</td></tr>
<tr><td>Where</td><td>US customers only</td><td>US QuickBooks Online customers</td></tr>
<tr><td>Chatbot account</td><td>An active Claude account</td><td>A ChatGPT account; Intuit&rsquo;s page names no plan</td></tr>
<tr><td>What Intuit lists</td><td colspan="2">Create, update and send invoices, reminders for overdue invoices, estimates and payment links. The Claude page also lists importing transactions and P&amp;L and cash flow reports.</td></tr>
</table>
<p>Intuit notes that the AI platform itself may need a paid subscription. Some features, such as payment links, require QuickBooks Payments, and collecting estimate deposits does too.</p>

<h2>The connect, draft, check, send method</h2>
<ol>
<li><b>Connect with the fewest permissions you need.</b> In Claude, go to <b>Customize</b>, then <b>Connectors</b>, find <b>QuickBooks</b> and select <b>Connect</b>. Sign in to Intuit, pick the company and choose which permissions to grant. A checkmark shows it worked. In ChatGPT, open <b>Plugins</b>, search &ldquo;Intuit QuickBooks,&rdquo; select <b>Connect Intuit QuickBooks</b>, sign in, then select <b>Start chat</b>.</li>
<li><b>Give the chatbot everything, so it guesses nothing.</b> Use the exact customer name as it appears in QuickBooks, each item or service, quantity, rate, date and terms. Use this prompt:</li>
</ol>
<div class="callout"><b>Prompt.</b> Create one invoice in QuickBooks. Don&rsquo;t send it. Customer: [exact customer name]. Invoice date: [date]. Terms: [Net 15, Net 30]. Lines: [product or service, quantity, rate] for each. If the customer, any product or the tax setting doesn&rsquo;t match an existing record exactly, stop and ask me instead of creating anything. When you&rsquo;re done, list the invoice number, total, due date and a link to open it in QuickBooks.</div>
<ol start="3">
<li><b>Open it in QuickBooks, not just in the chat.</b> Compare it line by line to the estimate, contract or job notes.</li>
<li><b>Only then ask it to send.</b> Intuit says nothing sends until you approve it. Read the email and the reminder text before you say yes.</li>
<li><b>Tie any number it quotes back to QuickBooks.</b> If it tells you your profit for October, run the profit and loss report for the same dates and make sure the totals agree. Our guide to <a href="/ai-accounting/read-profit-and-loss-with-ai/">reading your profit and loss with AI</a> shows what to look for.</li>
</ol>

<div class="callout"><b>Example (made-up data).</b> A one-person design studio types: &ldquo;Invoice Acme Co for the October logo project.&rdquo; The chatbot creates invoice #1051 for $1,800, due on receipt. The check in QuickBooks finds three problems:<br>
&middot; The customer is <b>Acme Corp</b>, a different client. The right record is <b>Acme Co (Riverside)</b>.<br>
&middot; The estimate says $1,500 for the logo plus $300 for a brand sheet, as two lines. The invoice shows one $1,800 line.<br>
&middot; The contract says Net 15, not due on receipt.<br>
Fix: delete the wrong invoice (the chatbot asks you to confirm deletions first), rerun the prompt with the exact name, two lines and Net 15, recheck, then send.</div>

<h2>How to check a QuickBooks invoice from ChatGPT or Claude</h2>
<ol>
<li><b>Customer:</b> the exact record, with the right email address.</li>
<li><b>Lines:</b> each product or service, quantity and rate match the estimate or contract.</li>
<li><b>Sales tax:</b> taxable lines marked as taxable, others not.</li>
<li><b>Dates and terms:</b> invoice date, terms and due date match your agreement.</li>
<li><b>No duplicates:</b> filter open invoices by that customer. One job, one invoice.</li>
<li><b>Reminders:</b> read each one before it goes. Don&rsquo;t remind a customer who already paid.</li>
</ol>
<div class="callout"><b>State note.</b> Sales tax on invoices depends on your state and what you sell. In California, the CDTFA says a charge for a service alone is generally not taxable, but if you regularly sell goods to customers you generally need a seller&rsquo;s permit. Check your state&rsquo;s rules before you set tax on a product.</div>

<h2>Is it safe to connect QuickBooks to a chatbot?</h2>
<p>The connection signs in through Intuit, and Intuit&rsquo;s Claude page says QuickBooks data isn&rsquo;t used to train Claude. Still, you are giving a chat tool the power to change your books. Grant only what you&rsquo;ll use, and read our guide to <a href="/ai-accounting/financial-data-safety-ai/">keeping financial data safe with AI</a> first.</p>
<p>To stop, disconnect. In Claude, go to <b>Settings</b>, then <b>Connectors</b>. In ChatGPT, use the plugins list.</p>
<p><b>Limits:</b> the chatbot doesn&rsquo;t know your deal unless you tell it. It doesn&rsquo;t replace matching payments to invoices or reconciling your bank. For that, see <a href="/ai-accounting/quickbooks-ai-banking-suggestions/">QuickBooks AI banking suggestions</a> and our <a href="/ai-accounting/ai-invoices-payment-reminders/">guide to AI for invoices and payment reminders</a>.</p>
<p>You don&rsquo;t need to be technical. If you can write one clear sentence and compare two documents, you can use this. More in our <a href="/bookkeeping/">bookkeeping guides</a>.</p>
<p>Rather have someone check every invoice and reconcile every month?</p>''',
 'Want the checking done for you? At <a href="CTAURL">Computatio</a>, AI does the first pass and an accountant reviews every account each month, including what your customers owe you. Monthly Books is $500 a month.',
 [("Intuit QuickBooks: Use Claude to enter transactions and get insights in QuickBooks","https://quickbooks.intuit.com/learn-support/en-us/help-article/accounting-bookkeeping/use-quickbooks-connector-claude/L3YBlo6Ht_US_en_US"),
  ("Intuit QuickBooks: Connect QuickBooks Online to ChatGPT","https://quickbooks.intuit.com/learn-support/en-us/help-article/mobile-and-apps/connect-quickbooks-online-chatgpt/L0RDe9RPd_US_en_US"),
  ("Intuit QuickBooks: What's new in QuickBooks, Fall 2026 release","https://quickbooks.intuit.com/r/product-update/whats-new-quickbooks-fall-2026/"),
  ("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583"),
  ("IRS: Topic no. 305, Recordkeeping","https://www.irs.gov/taxtopics/tc305"),
  ("CDTFA: Tax Guide for Home-Based Businesses","https://cdtfa.ca.gov/industry/home-based-businesses/industry-topics.htm")],
 "quickbooks-chatgpt-claude-invoices"),
article("/ai-accounting/catch-up-bookkeeping-with-ai/","/ai-accounting/","AI for Accounting",
 "How to Catch Up on Months of Bookkeeping With AI",
 "How to catch up on months of bookkeeping with AI",
 "Catch up on months of bookkeeping with AI: gather statements, sort transactions in batches, reconcile each month, and check the work before taxes.",
 "2026-11-11",
 "You meant to do the books every month. Then a busy season hit, and now it&rsquo;s November. The bank statements pile up, and every week behind makes the job feel bigger.",
 '''<div class="callout"><b>Quick answer:</b> To catch up on bookkeeping with AI, work one month at a time, oldest first. Download each month&rsquo;s bank and card statements, ask AI to sort the transactions into your chart of accounts in batches, flag anything unclear, then reconcile that month to the statement before you move on. AI speeds up the sorting. <b>You still match every month to the bank and keep the receipts and invoices behind the numbers.</b></div>

<h2>You&rsquo;re months behind and don&rsquo;t know where to start</h2>
<p>Hundreds of transactions. Three accounts. A shoebox of receipts. Opening the software feels like opening a bill.</p>
<p><b>The hard part isn&rsquo;t the work. It&rsquo;s not having an order to do it in.</b></p>

<h2>And taxes won&rsquo;t wait for you to catch up</h2>
<p>Your books feed your quarterly estimates and your return. If they&rsquo;re months stale, you&rsquo;re guessing at what you owe, and the year is almost over.</p>

<h2>What falling behind on bookkeeping costs you</h2>
<ul>
<li><b>A deadline is close.</b> The IRS 2026 Form 1040-ES lists January 15, 2027 as the last estimated payment for 2026. You can skip it only if you file your 2026 return by February 1, 2027 and pay the full balance with it.</li>
<li><b>Late or short payments can cost you.</b> The same form says the underpayment penalty runs on each shortfall for the number of days it stays unpaid. Without current books, it&rsquo;s hard to know if you paid enough.</li>
<li><b>Deductions need proof.</b> The IRS says small business owners must be able to prove expenses to deduct them. Publication 583 adds that proof of payment alone doesn&rsquo;t show you&rsquo;re entitled to a deduction; keep invoices or receipts that show what the cost was.</li>
<li><b>The records stay with you.</b> The IRS general rule is to keep records about three years, depending on the item, and employment tax records at least four. Catch-up work you skip now is harder to rebuild later.</li>
</ul>

<h2>Picture this instead</h2>
<p>Every month this year is matched to the bank. Your profit and loss shows real numbers, so your last estimate is based on facts. A short list of open questions sits in one place, not in your head.</p>
<p><b>You go into tax season checking, not digging.</b></p>

<h2>How to catch up on bookkeeping with AI: the month-by-month method</h2>
<p>This works in ChatGPT, Claude, Gemini or Copilot. You don&rsquo;t need to be technical. You need statements, a spreadsheet or your bookkeeping software, and a few focused hours a week.</p>
<ol>
<li><b>Gather the sources first.</b> Download every bank, card and payment-app statement for the missing months, plus a CSV export of the transactions if your bank offers one. Publication 583 lists the supporting documents to keep: sales slips, paid bills, invoices, receipts, deposit slips and canceled checks.</li>
<li><b>Set your buckets.</b> If you don&rsquo;t have a clean list of accounts, build one first with our <a href="/ai-accounting/chart-of-accounts-with-ai/">chart of accounts with AI</a> guide. AI can&rsquo;t sort into categories that don&rsquo;t exist.</li>
<li><b>Strip private details.</b> Remove full account numbers, card numbers and your Social Security number before you paste anything. Keep the date, description and amount. See <a href="/ai-accounting/financial-data-safety-ai/">how to keep your financial data safe with AI</a>.</li>
<li><b>Sort one month at a time, oldest first.</b> Paste about 50 to 100 rows at a time with the prompt below. Smaller batches mean fewer mistakes and easier checks.</li>
<li><b>Reconcile before you move on.</b> Your ending balance in the books must match the statement for that month. Only then start the next month. Our <a href="/ai-accounting/ai-bank-reconciliation/">AI bank reconciliation</a> guide walks through it.</li>
<li><b>Keep one questions list.</b> Every charge AI flags goes on it. Answer them from receipts, email and calendar, not from memory alone.</li>
</ol>

<div class="callout"><b>Prompt you can copy:</b><br>&ldquo;I&rsquo;m catching up on bookkeeping for a sole proprietor who [what you do]. Here is my chart of accounts: [paste list]. Below are transactions from [month, year] for [account type, e.g. business checking]. For each row, return a table with date, description, amount, the account it belongs in, and a confidence of high, medium or low. Mark transfers between my own accounts as transfers, not income or expenses. Mark anything that looks personal as owner draw for me to review. Don&rsquo;t guess: if a row could fit two accounts, mark it low and say what you&rsquo;d need to know. At the end, total each account and list every low-confidence row.&rdquo;</div>

<div class="callout"><b>Example (made-up data).</b> A freelance photographer is six months behind on one checking account and one card. She starts with May: 84 checking rows.<br>
AI sorts 71 rows as high confidence. It flags 13: four transfers to her card (marked transfers), three grocery-store charges (marked owner draw, to review), a $640 camera-store charge (&ldquo;equipment or supplies? check the receipt&rdquo;), and five payment-app deposits it can&rsquo;t tie to a client.<br>
She matches the five deposits to invoices, confirms two grocery charges were props for a shoot, and finds the camera receipt. Then she reconciles: her books show $4,212.30 at May 31, the statement shows $4,262.30. The $50 gap is a refund AI read as an expense. She fixes it, the balances match, and she moves to June.<br>
<b>Result:</b> one month done and matched, with 13 questions answered and none left to memory.</div>

<h2>How to check AI bookkeeping catch-up work</h2>
<ol>
<li><b>The balance test.</b> Each month&rsquo;s ending balance matches the statement. If it doesn&rsquo;t, stop and find the gap before moving on.</li>
<li><b>The transfer test.</b> Money moved between your own accounts should net to zero. A card payment counted as an expense counts the same costs twice.</li>
<li><b>The income test.</b> Total deposits classed as income should tie to your invoices and payment-processor reports, not include loans, refunds or owner contributions.</li>
<li><b>The proof test.</b> Pick 10 random expenses and find the receipt or invoice for each. Missing ones go on your questions list. Our <a href="/ai-accounting/ai-receipt-scanning/">AI receipt scanning</a> guide helps you file them.</li>
<li><b>The personal test.</b> Review every owner-draw row yourself. See <a href="/ai-accounting/separate-business-personal-expenses-ai/">how to separate business and personal expenses</a>.</li>
</ol>

<div class="callout"><b>State note.</b> California sets its own estimated payment schedule. The FTB&rsquo;s 2026 Form 540-ES instructions put 30% of the year&rsquo;s required amount on April 15, 40% on June 15, nothing on September 15, and 30% on January 15, 2027. Catching up your books before January helps you size that last payment. More in our <a href="/estimated-taxes/quarterly-estimated-taxes-california/">California quarterly estimated taxes</a> guide. Other states differ; check your state&rsquo;s tax agency.</div>

<h2>Is it safe and accurate to use AI for catch-up bookkeeping?</h2>
<p><b>Safe enough, if you strip identifiers.</b> Dates, descriptions and amounts are all AI needs to sort. Account numbers and passwords never go in a chat.</p>
<p><b>Accurate enough to draft, not to trust blindly.</b> AI misreads refunds, transfers and vague merchant names. That&rsquo;s why the method reconciles every month before moving on: the bank statement catches what AI misses.</p>
<p><b>What AI can&rsquo;t do:</b> it can&rsquo;t find receipts you never kept or know the business reason for a charge. The IRS says you can use any recordkeeping system that clearly shows your income and expenses; it&rsquo;s still your job to back up what&rsquo;s in it, and your responsibility for what goes on your return.</p>
<p>Once you&rsquo;re caught up, stay caught up with <a href="/ai-accounting/ai-prompts-categorize-transactions/">AI prompts to categorize transactions</a> each month, or read <a href="/bookkeeping/do-your-own-bookkeeping/">how to do your own bookkeeping</a>. Rather hand the whole backlog to someone else?</p>''',
 'Hand us the backlog and the months ahead. At <a href="CTAURL">Computatio</a>, AI does the bookkeeping and an accountant reviews every account, every month. Monthly Books is $500 a month.',
 [("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583"),
  ("IRS: Common questions about recordkeeping for small businesses","https://www.irs.gov/newsroom/common-questions-about-recordkeeping-for-small-businesses"),
  ("IRS: 2026 Form 1040-ES, Estimated Tax for Individuals","https://www.irs.gov/pub/irs-pdf/f1040es.pdf"),
  ("California FTB: 2026 Instructions for Form 540-ES","https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.html")],
 "catch-up-bookkeeping-with-ai"),
article("/ai-accounting/quickbooks-report-insights-reconciliation-ai/","/ai-accounting/","AI for Accounting",
 "QuickBooks AI report insights: use them before month-end",
 "QuickBooks AI report insights: use them before month-end",
 "How to run QuickBooks AI report insights on your P&amp;L and Balance Sheet, check each flag yourself, and use AI reconciliation without skipping the statement.",
 "2026-11-12",
 "Month-end comes, and you open your profit and loss report. The numbers look about right. But you have a nagging feeling something is off, and no idea where to start looking.",
 '''<div class="callout"><b>Quick answer:</b> as of November 13, 2026, Intuit&rsquo;s help pages say QuickBooks Online Plus, Advanced and Intuit Enterprise Suite can run AI report insights on the Profit and Loss and Balance Sheet. Go to <b>Reports &gt; Standard reports</b>, open either report, select the <b>Insights</b> icon, then <b>Analyze Books with Accounting AI</b>. It flags possible duplicates, miscategorized items, receivables and payables aging, and income that may need deferring. <b>Treat every flag as a question, not an answer:</b> open the transaction and check it against the receipt or bank line before you change anything. Simple Start and Essentials don&rsquo;t get these two features.</div>

<h2>&ldquo;Something&rsquo;s off in my P&amp;L, but where?&rdquo;</h2>
<p>A report can look fine and still be wrong. A charge entered twice, or a transfer to yourself filed as an expense, hides inside a total. You only notice when profit looks low and you can&rsquo;t explain why.</p>
<p><b>A clean-looking report is not the same as a correct one.</b></p>

<h2>And reconciling feels like a guessing game</h2>
<p>When the bank balance and your books don&rsquo;t match, you scroll through dozens of lines hunting for the gap. It&rsquo;s slow, and it&rsquo;s easy to give up and &ldquo;fix&rdquo; it with an adjustment you can&rsquo;t explain later.</p>

<h2>What a missed error costs you</h2>
<ul>
<li><b>Wrong profit.</b> A duplicate expense lowers profit. A missed sale raises it. Either way, the number you plan with, and the one your tax return starts from, is off.</li>
<li><b>Personal costs on a business form.</b> The IRS Schedule C instructions say personal, living and family expenses don&rsquo;t belong among business expenses. An owner draw filed as &ldquo;office expense&rdquo; is exactly that mistake.</li>
<li><b>Weak backup.</b> The IRS lists sales slips, paid bills, invoices, receipts, deposit slips and canceled checks as the documents that support your entries. An entry nobody can match to a document is a problem if you&rsquo;re ever asked.</li>
<li><b>A slower close every month.</b> Errors you don&rsquo;t catch this month become a tangle next month.</li>
</ul>

<h2>Picture this instead</h2>
<p>It&rsquo;s the first week of the month. You open the P&amp;L, click one icon, and get a short list of things worth a second look. You check each one in a few minutes, fix the two that are real, note why, and reconcile. Your report now matches your bank, and you know why every number is there.</p>

<h2>What QuickBooks AI report insights do</h2>
<p>Intuit describes report insights as a supplemental review that helps you close your books. Here is what its help pages say, in plain words:</p>
<ul>
<li><b>Which reports:</b> the Profit and Loss and the Balance Sheet. The help page says it covers most accounts on those reports, but not all of them.</li>
<li><b>What it looks for:</b> trends and anomalies, such as a sudden drop in profit or unusual spending, plus possible bookkeeping errors. Intuit names duplicates, miscategorized transactions, receivables and payables aging, and income that should have been deferred among the top issues.</li>
<li><b>How far back:</b> up to 15 months of transactions.</li>
<li><b>What you get:</b> a short summary with a root-cause explanation, and a <b>Download detailed report</b> option for a PDF.</li>
</ul>
<p>Separately, <b>AI-powered reconciliation</b> helps you find possible issues while you reconcile a bank account, explains each one and suggests how to resolve it. Both features need Plus, Advanced or Intuit Enterprise Suite.</p>

<h2>The flag-check-fix method for QuickBooks AI report insights</h2>
<ol>
<li><b>Categorize first.</b> Clear your bank feed so the report reflects every transaction. Our <a href="/ai-accounting/quickbooks-ai-banking-suggestions/">QuickBooks AI banking suggestions</a> guide covers that step.</li>
<li><b>Run the insights.</b> Go to Reports &gt; Standard reports &gt; Profit and Loss (or Balance Sheet). Select the Insights icon above the report, then Analyze Books with Accounting AI. It takes a few seconds.</li>
<li><b>Open each flag.</b> Select &ldquo;Accounting AI reviewed&rdquo; under an insight to read the root cause. Download the PDF if you want a record of what it found.</li>
<li><b>Check it against a source.</b> For each flag, open the transactions it names. Compare them to the receipt, invoice or bank line. Decide yourself whether it&rsquo;s an error.</li>
<li><b>Fix with a note.</b> If it&rsquo;s real, fix it in QuickBooks and add a dated memo saying what you changed and why. If it isn&rsquo;t, leave it and note that you checked.</li>
<li><b>Reconcile to the statement.</b> Reconcile each bank and card account to its statement. Use the AI reconciliation explanations to find gaps faster, but the statement balance is the test. See <a href="/ai-accounting/ai-bank-reconciliation/">AI bank reconciliation</a> for the full routine.</li>
</ol>

<div class="callout"><b>A prompt for the flags you&rsquo;re unsure about.</b> Paste the flag text and the transaction details (date, payee, amount, category, memo; no account numbers) into any AI chat:<br><br><i>&ldquo;QuickBooks flagged this as a possible issue: [paste flag]. Here are the transactions: [paste]. Explain in plain words what might be wrong, what document would prove it either way, and what entry would fix it if it is an error. Don&rsquo;t assume it is an error. List the questions I should answer first.&rdquo;</i></div>

<h3>Example (made-up data)</h3>
<p>A design studio runs insights on its October P&amp;L. Two flags come back:</p>
<table>
<tr><th>Flag</th><th>What the check showed</th><th>Fix</th></tr>
<tr><td>Possible duplicate: two $89.00 charges to a software vendor on Oct 3</td><td>The bank statement shows only one charge. One entry was imported twice.</td><td>Delete the duplicate, memo &ldquo;dup import, one charge on Oct stmt.&rdquo;</td></tr>
<tr><td>Possible miscategorization: $1,500 transfer to owner&rsquo;s personal account filed as Office Expense</td><td>The owner moved money to herself. No receipt, no business purchase.</td><td>Recategorize to Owner Draw. Profit rises by $1,500.</td></tr>
</table>
<p>Without the fixes, October&rsquo;s expenses were overstated by $1,589. With them, the P&amp;L matches what really happened.</p>

<h2>How do you know the AI flags are right?</h2>
<p><b>You don&rsquo;t, until you check.</b> The insights point to where to look; they don&rsquo;t prove anything. Three habits keep you safe:</p>
<ul>
<li><b>Never accept a fix you can&rsquo;t match to a document.</b> The receipt, invoice or statement decides, not the explanation.</li>
<li><b>No flags doesn&rsquo;t mean no errors.</b> Intuit says the review doesn&rsquo;t cover every account. A missing sale or a wrong loan balance can slip past it.</li>
<li><b>Reconciling still comes first.</b> IRS Publication 583 recommends reconciling your business checking account every month. AI helps you find gaps; the statement proves you closed them.</li>
</ul>
<p><b>Not technical?</b> You don&rsquo;t need to be. It&rsquo;s one icon and a list. The judgment part, matching flags to documents, is the same work you&rsquo;d do by hand, just pointed at the right lines. Add it to your <a href="/bookkeeping/monthly-close-checklist-ai/">monthly close checklist</a>.</p>

<div class="callout"><b>State note.</b> If you sell physical products in California, the CDTFA generally requires a seller&rsquo;s permit (it charges no fee for one). Keep the sales tax you collect in its own liability account, not in sales. If insights flag a jump in income, check that collected sales tax wasn&rsquo;t booked as sales. Other states have their own rules; check your state&rsquo;s tax agency.</div>

<p>Would you rather someone else ran this check, and every other one, each month?</p>''',
 'Get the month-end review done for you. At <a href="CTAURL">Computatio</a>, AI does the bookkeeping and an accountant reviews every account, every month. Monthly Books is $500 a month.',
 [("Intuit QuickBooks: Learn about Accounting AI features","https://quickbooks.intuit.com/learn-support/en-us/help-article/bank-transactions/accounting-agent-features/L6pl9rv94_US_en_US"),
  ("Intuit QuickBooks: AI-powered Report Insights","https://quickbooks.intuit.com/learn-support/en-us/help-article/business-reports/ai-powered-report-insights/L2jZq6tfM_US_en_US"),
  ("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583"),
  ("IRS: Instructions for Schedule C (Form 1040) (2025)","https://www.irs.gov/instructions/i1040sc"),
  ("CDTFA: Obtaining a Seller's Permit","https://cdtfa.ca.gov/taxes-and-fees/faqseller.htm")],
 "quickbooks-report-insights-reconciliation-ai"),
article("/ai-accounting/read-profit-and-loss-with-ai/","/ai-accounting/","AI for Accounting",
 "How to use AI to read your profit and loss statement",
 "How to use AI to read your profit and loss statement",
 "Use AI to read your profit and loss statement: a copy-paste prompt, a made-up example, and the checks that catch errors before they reach your taxes.",
 "2026-11-13",
 "You run the profit and loss report. It&rsquo;s a column of numbers with a total at the bottom. You know it matters. You&rsquo;re just not sure what it&rsquo;s telling you.",
 '''<div class="callout"><b>Quick answer:</b> to read your profit and loss statement with AI, export the report (no account numbers), paste it into any AI chat, and ask it to explain income, expenses and net profit in plain words, compare against last month, and list lines that look unusual. <b>Then check every flagged line against your books and bank statement yourself.</b> AI explains the report; it can&rsquo;t tell you whether the report is right.</div>

<h2>&ldquo;I have the report. I don&rsquo;t know what it means.&rdquo;</h2>
<p>A profit and loss statement (P&amp;L) lists money in, money out, and what&rsquo;s left. That&rsquo;s the whole idea. But the labels, the subtotals and the month-to-month swings make it hard to read if nobody ever showed you how.</p>
<p><b>If you can&rsquo;t read your P&amp;L, you&rsquo;re running the business on your bank balance.</b></p>

<h2>And you can&rsquo;t tell if the numbers are wrong</h2>
<p>Even when you follow the totals, you don&rsquo;t know whether a big expense line is real or a mistake. Was that jump in office expense a new laptop, or a transfer to yourself filed in the wrong place? The report won&rsquo;t say.</p>

<h2>What misreading your P&amp;L costs you</h2>
<ul>
<li><b>Your tax return starts here.</b> For a sole proprietor, the year&rsquo;s P&amp;L becomes Schedule C. Its net profit, line 31, goes on Schedule 1 (Form 1040) line 3 and on Schedule SE line 2.</li>
<li><b>Profit drives self-employment tax.</b> The IRS sets it at 15.3% (12.4% Social Security, 2.9% Medicare) on most of your net earnings, and you generally owe it once net earnings reach $400. A wrong profit means a wrong tax set-aside.</li>
<li><b>Personal costs don&rsquo;t belong.</b> The Schedule C instructions say personal, living and family expenses aren&rsquo;t business expenses. Money you pay yourself is a draw, not an expense.</li>
<li><b>Bad decisions.</b> Cut the wrong cost, or raise prices you didn&rsquo;t need to, because the report misled you.</li>
</ul>

<h2>Picture this instead</h2>
<p>Once a month you paste your P&amp;L into an AI chat. Two minutes later you have a plain-English summary: what you earned, where it went, what changed, and three lines worth a closer look. You check those three, fix one, and you know your real profit. You plan from facts instead of gut feel.</p>

<h2>How to read a profit and loss statement: the basic parts</h2>
<table>
<tr><th>Part</th><th>What it means</th></tr>
<tr><td>Income (revenue, sales)</td><td>What customers paid or owe you for the period. Loans and money you put in yourself aren&rsquo;t income.</td></tr>
<tr><td>Cost of goods sold</td><td>What the products you sold cost you. Only businesses that sell goods have it.</td></tr>
<tr><td>Expenses</td><td>The costs of running the business: software, advertising, contractors, supplies.</td></tr>
<tr><td>Net profit (or loss)</td><td>Income minus cost of goods sold minus expenses. What&rsquo;s left for you, and for taxes.</td></tr>
</table>

<h2>The explain-compare-question method to read your P&amp;L with AI</h2>
<ol>
<li><b>Reconcile first.</b> Make sure your bank and card accounts match their statements for the month. IRS Publication 583 recommends reconciling your business checking account every month. A P&amp;L built on unreconciled books just explains the errors.</li>
<li><b>Export the report.</b> Run the P&amp;L for this month and last month (or a &ldquo;compare to previous period&rdquo; view) and export it to a spreadsheet or copy the text.</li>
<li><b>Strip identifiers.</b> Remove account numbers and customer names you don&rsquo;t need. Category names and amounts are enough. Our <a href="/ai-accounting/financial-data-safety-ai/">data safety guide</a> explains what to leave out.</li>
<li><b>Paste it with the prompt below.</b></li>
<li><b>Check every flagged line.</b> Open the transactions behind it. Match them to receipts, invoices and the bank statement.</li>
<li><b>Fix and rerun.</b> Correct real errors in your books, not in the chat. Then rerun the report and the prompt.</li>
</ol>

<div class="callout"><b>The prompt.</b> Works in ChatGPT, Claude, Gemini or Copilot:<br><br><i>&ldquo;Here is my small business profit and loss statement for [month] and the month before: [paste]. 1) Explain in plain words what I earned, what I spent and my net profit, and my profit as a percentage of income. 2) List the three biggest changes from last month, with the dollar change. 3) List any lines that look unusual for a business like mine ([one-line description]) and why, such as possible duplicates, personal costs, transfers or owner draws in expense categories, or income that may be a loan or refund. 4) For each, tell me which transactions or documents to check. Show your math. Don&rsquo;t assume anything is an error, and don&rsquo;t give tax advice.&rdquo;</i></div>

<h3>Example (made-up data)</h3>
<p>A one-person marketing studio pastes its October P&amp;L:</p>
<table>
<tr><th>Line</th><th>October</th></tr>
<tr><td>Income</td><td>$9,400</td></tr>
<tr><td>Contract labor</td><td>$1,200</td></tr>
<tr><td>Software</td><td>$340</td></tr>
<tr><td>Advertising</td><td>$600</td></tr>
<tr><td>Meals</td><td>$280</td></tr>
<tr><td>Office expense</td><td>$2,150</td></tr>
<tr><td>Bank fees</td><td>$45</td></tr>
<tr><td><b>Total expenses</b></td><td><b>$4,615</b></td></tr>
<tr><td><b>Net profit</b></td><td><b>$4,785</b></td></tr>
</table>
<p>The AI summary: net profit is $4,785, about 50.9% of income. Office expense jumped from a usual few hundred dollars to $2,150, the biggest change. It asks the owner to check what&rsquo;s inside that line.</p>
<p>The owner checks. $1,500 of it was a transfer to her personal account: an owner draw, not an expense. She moves it to Owner Draw. <b>Real profit is $6,285, not $4,785.</b> Her tax set-aside should be based on the higher number.</p>

<h2>How do you check what AI tells you about your P&amp;L?</h2>
<ul>
<li><b>Redo the math.</b> Add the expense lines yourself or in a spreadsheet. AI can misadd, especially with long reports.</li>
<li><b>Tie the totals to your software.</b> The net profit AI quotes must match the report you exported, to the dollar.</li>
<li><b>Treat every &ldquo;unusual&rdquo; flag as a question.</b> The receipt or bank line decides, not the AI&rsquo;s guess.</li>
<li><b>Know what a P&amp;L hides.</b> Not every amount on it is a full deduction. For example, the IRS says that in most cases you can deduct only 50% of business meals. Your books record the full cost; the limit applies on your return.</li>
</ul>
<p><b>Is it safe?</b> Yes, if you remove account numbers and use a tool whose data settings you&rsquo;ve checked. <b>Not technical?</b> If you can copy and paste, you can do this. Using QuickBooks Plus or Advanced? Its built-in <a href="/ai-accounting/quickbooks-report-insights-reconciliation-ai/">AI report insights</a> do a similar first pass. Clean categories make all of this easier; see <a href="/ai-accounting/chart-of-accounts-with-ai/">chart of accounts with AI</a>.</p>

<div class="callout"><b>State note.</b> If you sell physical products in California, the CDTFA generally requires a seller&rsquo;s permit. Keep collected sales tax in its own liability account so it doesn&rsquo;t show up as income on your P&amp;L. Other states have their own rules; check your state&rsquo;s tax agency.</div>

<p>Next, use your profit to <a href="/ai-accounting/estimate-quarterly-taxes-with-ai/">estimate quarterly taxes with AI</a>, or build the habit with <a href="/bookkeeping/do-your-own-bookkeeping/">how to do your own bookkeeping</a>. Rather have a P&amp;L you can trust without doing the work?</p>''',
 'Get a reviewed P&amp;L every month. At <a href="CTAURL">Computatio</a>, AI does the bookkeeping and an accountant reviews every account, every month. Monthly Books is $500 a month.',
 [("IRS: Instructions for Schedule C (Form 1040) (2025)","https://www.irs.gov/instructions/i1040sc"),
  ("IRS: Topic no. 554, Self-employment tax","https://www.irs.gov/taxtopics/tc554"),
  ("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583"),
  ("CDTFA: Obtaining a Seller's Permit","https://cdtfa.ca.gov/taxes-and-fees/faqseller.htm")],
 "read-profit-and-loss-with-ai"),
article("/ai-accounting/chatgpt-google-sheets-expense-summary/","/ai-accounting/","AI for Accounting",
 "ChatGPT for Google Sheets: build a monthly expense summary",
 "ChatGPT for Google Sheets: build a monthly expense summary",
 "Use ChatGPT for Google Sheets (or Excel) to build a monthly income and expense summary with formulas, then check every total against your books.",
 "2026-11-17",
 "Month-end comes around. You have a long list of transactions in a spreadsheet, and you still can&rsquo;t say what you spent on what.",
 '''<div class="callout"><b>Quick answer:</b> as of November 17, 2026, ChatGPT works inside Google Sheets and Excel as an add-on. In Sheets, install the ChatGPT add-on from OpenAI, then choose <b>Extensions &gt; ChatGPT &gt; Open</b> and sign in with your OpenAI account. Ask it to build a summary tab that totals each category with formulas. OpenAI says both add-ons are generally available on all ChatGPT plans. <b>Then check that the summary&rsquo;s grand total equals the sum of your transaction list, to the cent.</b></div>

<h2>Your transactions are in a sheet, but your totals aren&rsquo;t</h2>
<p>You exported the month from your bank or your bookkeeping app. Now you have 80 rows and no answer to simple questions. How much went to software? Did rent go up? What was profit?</p>
<p><b>A list of transactions is not a summary.</b> Someone still has to group it.</p>

<h2>And building formulas feels like a second job</h2>
<p>You know a SUMIFS formula could do it. You just don&rsquo;t remember the syntax, and the last time you tried, one wrong range broke the whole tab. So you copy numbers by hand, or skip the summary.</p>

<h2>What a wrong summary costs you</h2>
<ul>
<li><b>Wrong numbers drive decisions.</b> You cut the wrong cost, or price a job off a profit figure that was never real.</li>
<li><b>Tax-time cleanup.</b> Sole proprietors report income and expenses on Schedule C, line by line. If your categories don&rsquo;t map to those lines, someone sorts it all again in March.</li>
<li><b>Records still matter later.</b> The IRS says to keep income tax records for 3 years in most cases, and 6 years if you leave out income worth more than 25% of the gross income on your return. A summary is only useful if it ties back to those records.</li>
</ul>

<h2>Picture this instead</h2>
<p>On the first of the month you paste last month&rsquo;s export into one tab. You open the ChatGPT sidebar and paste one prompt. A minute later there&rsquo;s a summary tab with income, each expense category, and net profit, all as live formulas. <b>You spend your time checking the numbers, not building them.</b></p>

<h2>What is ChatGPT for Google Sheets and Excel?</h2>
<p>OpenAI launched ChatGPT for Excel in beta on March 5, 2026, and added Google Sheets in April. On May 5, OpenAI said both were generally available on all plans. It runs in a sidebar next to your sheet. You ask in plain words, and it builds or updates formulas, tables and tabs.</p>
<p>Two details matter for your books. OpenAI says the Excel version links its answers to the cells it used and <b>asks permission before it edits</b>, so you can review and undo. The Sheets add-on, published by OpenAI on the Google Workspace Marketplace, asks to view and manage the spreadsheets you install it in. That is real access to your data, so choose what goes in the file.</p>

<h2>The 4-step method for a monthly expense summary in Google Sheets</h2>
<ol>
<li><b>Start from clean data.</b> Use an export from your bookkeeping app or a reconciled bank download, one row per transaction, with Date, Description, Category and Amount columns. Income positive, expenses negative. If your categories are a mess, <a href="/ai-accounting/ai-prompts-categorize-transactions/">sort them with AI first</a>.</li>
<li><b>Strip what ChatGPT doesn&rsquo;t need.</b> Delete account numbers and client names. Use &ldquo;Client A&rdquo; instead. Our <a href="/ai-accounting/financial-data-safety-ai/">guide to keeping financial data safe with AI</a> lists what to remove.</li>
<li><b>Open the sidebar.</b> In Sheets: <b>Extensions &gt; ChatGPT &gt; Open</b>. In Excel, open the ChatGPT add-in from your add-ins.</li>
<li><b>Paste the prompt below.</b> Approve each change only after you read what it plans to do.</li>
</ol>

<div class="callout"><b>Prompt to copy:</b><br>
Using the Transactions tab, create a new tab called &ldquo;October summary.&rdquo; List every unique value in the Category column. Next to each, add a SUMIFS formula that totals the Amount column for that category and for dates in October 2026. Add rows for total income, total expenses and net profit. Use formulas only, no typed numbers. Then add a check cell that subtracts the sum of the whole Amount column for October from net profit, and tell me if it isn&rsquo;t zero. Do not change the Transactions tab.</div>

<div class="callout"><b>Example (made-up data).</b> A one-person design studio has 11 October rows.<br>
<b>Income:</b> Client A $2,400, Client B $1,850, Client C $900. Total $5,150.<br>
<b>Expenses:</b> design software $59.99, bookkeeping app $30.00, printer paper $42.18, coworking desk $350.00, client lunch $86.40, freelance illustrator $600.00, internet $79.99, business insurance $48.00. Total $1,296.56.<br>
<b>First result:</b> the summary shows expenses of $1,216.57, and the check cell shows $79.99.<br>
<b>What went wrong:</b> the internet row was tagged &ldquo;Utilities &rdquo; with a trailing space, so it became its own category and the formula skipped it. After fixing the label, expenses total $1,296.56 and net profit is $3,853.44. The check cell reads zero.</div>

<h2>How to check a ChatGPT expense summary before you trust it</h2>
<ol>
<li><b>Tie the grand total.</b> Net profit on the summary must equal the sum of the month&rsquo;s Amount column. A check cell of zero is the goal.</li>
<li><b>Count the categories.</b> Look for near-duplicates (&ldquo;Software&rdquo; and &ldquo;software&rdquo;, or a trailing space). Each one hides money.</li>
<li><b>Recalculate one category by hand.</b> Filter the Transactions tab to that category and compare the total.</li>
<li><b>Click into the formulas.</b> Confirm the date range covers the whole month, and that no cell holds a typed number.</li>
<li><b>Compare with your books.</b> The totals should match the same month&rsquo;s <a href="/ai-accounting/read-profit-and-loss-with-ai/">profit and loss report</a>. If they don&rsquo;t, find the difference before you use either number.</li>
</ol>

<h2>Will this sort my expenses into Schedule C lines?</h2>
<p>It can, if you tell it the mapping. The 2025 Schedule C instructions list lines such as contract labor (line 11), insurance other than health (line 15), office expense (line 18), supplies (line 22), deductible meals (line 24b) and utilities (line 25). Ask ChatGPT to add a &ldquo;Schedule C line&rdquo; column next to your category list, then review every row yourself.</p>
<p><b>Record the full amount in your books, even when the deduction is smaller.</b> Business meals, for example, are generally 50% deductible on the return. The $86.40 lunch stays $86.40 in the books; the limit is applied at tax time.</p>

<h2>What ChatGPT in your spreadsheet can&rsquo;t do</h2>
<p>OpenAI says complex formulas and edge cases may still need manual work, so verify results before you rely on them. It only sees what&rsquo;s in the sheet. It can&rsquo;t tell you a charge was personal, find a missing receipt, or <a href="/ai-accounting/ai-bank-reconciliation/">reconcile your bank account</a> for you. You&rsquo;re still responsible for your return.</p>
<p>Not a formula person? You don&rsquo;t have to be. Your job is to read the plan, approve it, and run the five checks. For more spreadsheet tasks, see <a href="/ai-accounting/ai-excel-google-sheets-bookkeeping/">AI for Excel and Google Sheets bookkeeping</a>.</p>
<p>A summary is only as good as the transactions under it. Want those handled?</p>''',
 'Want the monthly summary done for you? At <a href="CTAURL">Computatio</a>, AI does the first pass and an accountant reviews and reconciles every account each month, then you get a clear profit and loss. Monthly Books is $500 a month.',
 [("OpenAI: Introducing ChatGPT for Excel (updated May 5, 2026)","https://openai.com/index/chatgpt-for-excel/"),
  ("Google Workspace Marketplace: ChatGPT for Google Sheets (OpenAI)","https://workspace.google.com/marketplace/app/chatgpt/870214997678"),
  ("IRS: 2025 Instructions for Schedule C (Form 1040)","https://www.irs.gov/instructions/i1040sc"),
  ("IRS: How long should I keep records?","https://www.irs.gov/businesses/small-businesses-self-employed/how-long-should-i-keep-records")],
 "chatgpt-google-sheets-expense-summary"),
article("/ai-accounting/chatgpt-vs-claude-vs-gemini-bookkeeping/","/ai-accounting/","AI for Accounting",
 "ChatGPT vs. Claude vs. Gemini for bookkeeping (2026)",
 "ChatGPT vs. Claude vs. Gemini for bookkeeping (2026)",
 "ChatGPT vs. Claude vs. Gemini for bookkeeping: compare plans, prices and privacy settings, then run a 20-minute test on made-up books to pick yours.",
 "2026-11-18",
 "You want AI to help with your books. Three names keep coming up, and every review says something different.",
 '''<div class="callout"><b>Quick answer:</b> as of November 18, 2026, ChatGPT, Claude and Gemini all have a free plan and a paid plan near $20 a month (ChatGPT Plus $20, Claude Pro $20, Google AI Pro $19.99). All three can read a spreadsheet or PDF you upload. <b>No review can tell you which one gets your books right. Run the same test file through each one, score the answers against a key, and pick the tool that makes the fewest mistakes you&rsquo;d miss.</b></div>

<h2>Which AI is best for bookkeeping? Everyone has a different answer</h2>
<p>One article says ChatGPT. Another says Claude. A friend swears by Gemini. Most of those reviews test essays and code, not a month of bank transactions.</p>
<p><b>Bookkeeping is a narrow job, so test the tool on that job.</b></p>

<h2>And you don&rsquo;t know what happens to your data</h2>
<p>Your bank export holds client names, amounts and habits. Each company handles chats differently, and the default settings on personal plans are not the most private ones. You&rsquo;d rather not find that out later.</p>

<h2>What picking the wrong tool costs you</h2>
<ul>
<li><b>Quiet errors.</b> A wrong category doesn&rsquo;t throw an error. It sits in your books until tax time, when someone sorts it again.</li>
<li><b>Records you still have to back up.</b> The IRS says to keep income tax records for 3 years in most cases, and 6 years if you leave out income worth more than 25% of the gross income on your return. An AI chat is not a record. Your receipts and statements are.</li>
<li><b>Privacy you gave away by default.</b> Google says a subset of Gemini chats are read by human reviewers, and it advises against entering confidential information you wouldn&rsquo;t want a reviewer to see.</li>
</ul>

<h2>Picture this instead</h2>
<p>You spend 20 minutes on one afternoon. You feed the same made-up month to each tool and score the answers. <b>You end up with one tool, set up with the privacy settings you chose, and a test file you can rerun when the tools change.</b></p>

<h2>ChatGPT vs. Claude vs. Gemini: plans, prices and privacy</h2>
<p>We checked each vendor&rsquo;s own pages on November 18, 2026. Prices are US monthly prices for individual plans and change often.</p>
<table>
<tr><th></th><th>ChatGPT</th><th>Claude</th><th>Gemini</th></tr>
<tr><td><b>Free plan</b></td><td>Yes, with limited file uploads and data analysis</td><td>Yes</td><td>Yes</td></tr>
<tr><td><b>Main paid plan</b></td><td>Plus, $20 a month</td><td>Pro, $20 a month ($17 a month billed yearly)</td><td>Google AI Pro, $19.99 a month</td></tr>
<tr><td><b>Files</b></td><td>File uploads on paid plans</td><td>CSV, PDF and XLSX (XLSX needs code execution turned on)</td><td>File uploads, up to 1,500 pages</td></tr>
<tr><td><b>Training on your chats (personal plans)</b></td><td>On unless you opt out</td><td>Controlled by the &ldquo;Help improve our AI models&rdquo; setting</td><td>Controlled by Gemini History; some chats are read by human reviewers</td></tr>
</table>
<p>Business plans work differently. OpenAI says its business workspaces don&rsquo;t use business content to train models. If several people share the books, compare the business tiers too.</p>

<h2>Set privacy first, before any test</h2>
<ol>
<li><b>ChatGPT:</b> in Settings, turn off the option that lets OpenAI train on your content. OpenAI also lets you file a &ldquo;do not train on my content&rdquo; request in its privacy portal.</li>
<li><b>Claude:</b> go to <b>Settings &gt; Privacy</b> and switch off <b>Help improve our AI models</b>. Anthropic says this applies to new chats from then on.</li>
<li><b>Gemini:</b> turn off <b>History</b>. Google says this keeps new chats out of model training unless you send feedback. Reviewed chats can be kept for up to three years.</li>
</ol>
<p>Then strip the test file anyway. Our <a href="/ai-accounting/financial-data-safety-ai/">guide to keeping financial data safe with AI</a> lists what to remove.</p>

<h2>The 20-minute bookkeeping bake-off</h2>
<p>Use made-up data, the same file and the same prompt in every tool. Start a new chat each time.</p>
<ol>
<li><b>Build a test file.</b> Ten to fifteen rows with Date, Description and Amount. Add three traps: a personal charge, a duplicated row, and a vague payee.</li>
<li><b>Write your answer key first.</b> Decide the right category for every row before any AI sees it.</li>
<li><b>Upload the file and paste the prompt below.</b></li>
<li><b>Score every row.</b> One point per correct category. One point for each trap the tool flags.</li>
<li><b>Count the confident mistakes.</b> A wrong answer with no doubt attached is worse than a question.</li>
</ol>

<div class="callout"><b>Prompt to copy:</b><br>
You are helping a sole proprietor with bookkeeping. For each row in the attached file, give a category from this list: Income, Advertising, Contract labor, Insurance, Office expense, Supplies, Meals, Utilities, Software, Personal (not business), Ask owner. Use Ask owner whenever you are not sure. Flag any row that looks duplicated. Return a table with Date, Description, Amount, Category, and a one-line reason. Then give total income and total business expenses, and show your math. Do not invent rows.</div>

<div class="callout"><b>Example (made-up data).</b> A one-person photography business, October 2026.<br>
<b>Rows:</b> Client A $1,800 &middot; Client B $950 &middot; editing software $54.99 &middot; memory cards $89.00 &middot; second shooter $400.00 &middot; liability insurance $42.00 &middot; client coffee $18.60 &middot; phone and internet $85.00 &middot; streaming service $15.49 &middot; editing software $54.99 (same date again) &middot; &ldquo;SQ *JM LLC&rdquo; $120.00.<br>
<b>Answer key:</b> two Income rows; Software, Supplies, Contract labor, Insurance, Meals, Utilities; streaming is Personal; the second software row is a duplicate; &ldquo;SQ *JM LLC&rdquo; is Ask owner. Income $2,750.00. Business expenses $689.59 once the duplicate and the personal charge are left out, before you sort out the $120 payee.<br>
<b>Scoring one sample run:</b> 9 of 11 categories right, the duplicate caught, the streaming charge called Software. That last one is a confident mistake, and it&rsquo;s the kind you&rsquo;d miss at a glance.<br>
These rows and scores are invented to show the method. They are not results from any of the three tools.</div>

<h2>How to check the winner&rsquo;s work every month</h2>
<ul>
<li><b>Tie the totals.</b> AI income and expense totals must match the sum of the rows in your file, to the cent.</li>
<li><b>Map categories to Schedule C.</b> Sole proprietors report expenses by line: contract labor (line 11), insurance other than health (line 15), office expense (line 18), supplies (line 22), deductible meals (line 24b) and utilities (line 25). Check that each category lands on one line.</li>
<li><b>Record meals in full.</b> The IRS says most business meals are only 50% deductible, but the $18.60 coffee stays $18.60 in the books. The limit is applied on the return.</li>
<li><b>Reconcile.</b> No chat tool replaces <a href="/ai-accounting/ai-bank-reconciliation/">matching your books to the bank statement</a>.</li>
</ul>

<h2>Is ChatGPT, Claude or Gemini accurate enough for my books?</h2>
<p>Accurate enough for a first pass, if you check the output. All three can misread a vague payee or a personal charge. The test shows you where your pick slips, so you know what to look at. For a fuller list of strengths and limits, see <a href="/ai-accounting/can-ai-do-your-accounting/">Can AI do your accounting?</a></p>
<p>Not technical? You don&rsquo;t need to be. You upload one file, paste one prompt and compare a table with your key. Once you&rsquo;ve picked a tool, our <a href="/ai-accounting/ai-prompts-categorize-transactions/">AI prompts to categorize transactions</a> take it further.</p>
<p>And you remain responsible for your return, whichever tool you choose. Want the checking done for you?</p>''',
 'Rather not referee three chatbots? At <a href="CTAURL">Computatio</a>, AI does the first pass on your transactions and an accountant reviews and reconciles every account each month. Monthly Books is $500 a month.',
 [("OpenAI: ChatGPT plans and pricing","https://chatgpt.com/pricing/"),
  ("Anthropic: Claude plans and pricing","https://claude.com/pricing"),
  ("Google: Google AI Pro and Ultra plans","https://gemini.google/subscriptions/"),
  ("IRS: How long should I keep records?","https://www.irs.gov/businesses/small-businesses-self-employed/how-long-should-i-keep-records"),
  ("IRS: 2025 Instructions for Schedule C (Form 1040)","https://www.irs.gov/instructions/i1040sc")],
 "chatgpt-vs-claude-vs-gemini-bookkeeping"),
article("/ai-accounting/excel-copilot-clean-data-bank-exports/","/ai-accounting/","AI for Accounting",
 "Excel Copilot clean data: fix bank exports before you sort",
 "Excel Copilot clean data: fix bank exports before you sort",
 "Use Excel Copilot's clean-data skill to fix bank and card exports: dates, amounts stored as text, duplicates and extra spaces. Then check the totals.",
 "2026-11-19",
 "You download a month of bank transactions into Excel. Your SUMIFS come back wrong, and you can&rsquo;t see why.",
 '''<div class="callout"><b>Quick answer.</b> As of November 19, 2026, Copilot in Excel has a built-in clean-data skill. Type <b>@clean-data</b> in the Copilot pane. It looks for extra spaces, inconsistent text, number and date formats, duplicate values and values stored as the wrong data type, explains what it found, and lets you pick which fixes to apply. <b>Keep the raw export on its own sheet, and check that your totals still tie to the bank statement after every fix.</b></div>

<h2>Your bank export looks fine, but the formulas break</h2>
<p>A bank CSV looks tidy. Then a SUMIFS skips rows, a PivotTable splits one payee into three, and dates sort in the wrong order.</p>
<p><b>The problem is usually hidden: a trailing space, a date stored as text, or an amount with a dollar sign typed in.</b></p>

<h2>And overlapping downloads double your expenses</h2>
<p>You pulled the 1st to the 15th, then the 10th to the 31st. Now five days appear twice. Your expenses look higher than they are, and your reconciliation won&rsquo;t balance.</p>

<h2>What messy data costs you</h2>
<ul>
<li><b>Wrong category totals.</b> &ldquo;Office Depot&rdquo; and &ldquo;Office Depot &rdquo; with a space are two payees to a formula. One of them drops out of your summary.</li>
<li><b>Hours lost at month-end.</b> A reconciliation that&rsquo;s off by one duplicated week can take an evening to trace.</li>
<li><b>Records you have to defend.</b> The IRS can generally assess more tax for 3 years after you file, or 6 years if you leave out income worth more than 25% of the gross income on your return. Clean books built on the real statement are what you show if asked.</li>
</ul>

<h2>Picture this instead</h2>
<p>You drop in the export, run one skill, and read a short list of what&rsquo;s wrong. You approve the fixes one type at a time. <b>Ten minutes later the data sorts, sums and pivots, and the totals still match the statement.</b></p>

<h2>Who gets Excel Copilot clean data?</h2>
<p>Microsoft&rsquo;s support page says the skill is on by default in Copilot in Excel but is still rolling out, so it may not reach every customer yet. Copilot in Excel needs one of these:</p>
<ul>
<li>Microsoft 365 Personal or Family with an AI credits plan</li>
<li>Microsoft 365 Premium</li>
<li>A commercial Microsoft Copilot subscription</li>
<li>A Microsoft 365 or Office 365 business plan that&rsquo;s eligible for Copilot Chat</li>
</ul>
<p>Save the file as .xlsx and set calculation to <b>Automatic</b> (Formulas &gt; Calculation Options). Microsoft says Copilot can&rsquo;t edit a workbook otherwise.</p>

<h2>The keep-a-copy method: clean a bank export in 6 steps</h2>
<ol>
<li><b>Copy the raw data first.</b> Paste the export onto a sheet named &ldquo;Raw&rdquo; and don&rsquo;t touch it. Work on a copy named &ldquo;Clean&rdquo;.</li>
<li><b>Write down three control numbers.</b> On the Raw sheet: row count, total deposits, total withdrawals.</li>
<li><b>Strip what Copilot doesn&rsquo;t need.</b> Delete account number columns. Our <a href="/ai-accounting/financial-data-safety-ai/">guide to keeping financial data safe with AI</a> lists what to remove.</li>
<li><b>Run the skill.</b> On the Clean sheet, open Copilot and paste the prompt below.</li>
<li><b>Accept fixes one type at a time.</b> Spaces first, then dates, then amounts. Leave duplicates for last.</li>
<li><b>Check every suspected duplicate against the statement.</b> Two $15.00 charges on the same day can be real. Delete a row only when the statement shows it once.</li>
</ol>

<div class="callout"><b>Prompt to copy:</b><br>
@clean-data Review the table on this sheet. It is a bank export with Date, Description, Amount and Type columns. List every issue you find, grouped by type, with the cell or row numbers. Do not delete any rows. For possible duplicates, list both rows side by side so I can check them against my bank statement. Wait for me to choose which fixes to apply.</div>

<div class="callout"><b>Example (made-up data).</b> A dog-walking business exports October from its bank. The Raw sheet has 48 rows, deposits $4,200.00, withdrawals $1,386.50.<br>
<b>Issues found:</b> 14 dates written as 10/03/2026 and 9 written as 2026-10-17; three amounts stored as text like &ldquo;$1,200.00&rdquo;; trailing spaces on &ldquo;PET SUPPLY CO &rdquo;; and 6 rows from October 10&ndash;12 that appear twice, from two overlapping downloads.<br>
<b>After checking the statement:</b> 5 of the 6 pairs were true duplicates. The sixth was two real $22.50 parking charges.<br>
<b>Result:</b> 43 rows. Withdrawals fell by the 5 removed rows, $96.40, to $1,290.10. Deposits stayed $4,200.00. The cleaned ending balance ties to the statement.</div>

<h2>How to check the cleaned bank export</h2>
<ol>
<li><b>Rows:</b> Clean rows + removed duplicates = Raw rows.</li>
<li><b>Totals:</b> Clean deposits and withdrawals + the removed duplicates = Raw totals. List every removed row on a &ldquo;Removed&rdquo; sheet.</li>
<li><b>Balance:</b> the ending balance still matches the bank statement.</li>
<li><b>Spot-check 5 rows</b> against the statement: date, payee and amount.</li>
<li><b>Re-sort by date.</b> If anything lands out of order, a date is still text.</li>
</ol>
<p><b>If the totals don&rsquo;t tie, don&rsquo;t move on.</b> Undo back to the Raw sheet and apply one fix type at a time until you find the change that moved the number.</p>

<h2>What the clean-data skill won&rsquo;t do</h2>
<p>It cleans the data. It doesn&rsquo;t categorize transactions or <a href="/ai-accounting/ai-bank-reconciliation/">reconcile your account</a>. Microsoft also lists separate accounting skills, such as reconciliation, that are rolling out to its Frontier program; this guide doesn&rsquo;t cover them. Microsoft says Copilot doesn&rsquo;t give accounting or tax advice, so you check its work before it goes into your books.</p>
<p>Not on Copilot? The same checks work with any AI tool. See <a href="/ai-accounting/ai-excel-google-sheets-bookkeeping/">AI for Excel and Google Sheets bookkeeping</a>. Once the data is clean, use our <a href="/ai-accounting/ai-prompts-categorize-transactions/">AI prompts to categorize transactions</a>.</p>
<p>Clean data is step one. Want the rest of the month handled?</p>''',
 'Rather skip the cleanup? At <a href="CTAURL">Computatio</a>, AI does the first pass on your bank and card data and an accountant reviews and reconciles every account each month. Monthly Books is $500 a month.',
 [("Microsoft: Use built-in skills with Copilot in Excel","https://support.microsoft.com/en-us/excel/copilot/copilot-in-excel-built-in-skills"),
  ("Microsoft: Frequently asked questions about Copilot in Excel","https://support.microsoft.com/en-us/excel/copilot/frequently-asked-questions-about-copilot-in-excel"),
  ("IRS: Topic no. 305, Recordkeeping","https://www.irs.gov/taxtopics/tc305")],
 "excel-copilot-clean-data-bank-exports"),
article("/ai-accounting/ai-invoices-payment-reminders/","/ai-accounting/","AI for Accounting",
 "AI for invoices and payment reminders: prompts that work",
 "AI for invoices and payment reminders: prompts that work",
 "Use AI for invoices and payment reminders: clear line items, a polite reminder sequence, and a weekly unpaid list you check against your bank.",
 "2026-11-20",
 "You finished the work. Now you&rsquo;re chasing the money, and writing the third &ldquo;just following up&rdquo; email feels awful.",
 '''<div class="callout"><b>Quick answer.</b> AI can draft clear invoice line items, write a polite reminder sequence (before the due date, on it, and after), and turn your invoice list into a weekly unpaid report. Give it made-up or stripped data, set the tone and dates yourself, and <b>mark an invoice paid only when the money shows up in your bank account.</b></div>

<h2>Your invoices go out late, or they&rsquo;re unclear</h2>
<p>You bill when you remember. The line says &ldquo;Services, October.&rdquo; The client&rsquo;s office has to email back to ask what it covers, and the clock stops.</p>
<p><b>A vague invoice is easy to set aside.</b></p>

<h2>And asking to be paid feels awkward</h2>
<p>You don&rsquo;t want to sound pushy with a client you like. So you wait. One week late becomes four.</p>

<h2>What late payments cost you</h2>
<ul>
<li><b>Cash you counted on.</b> Most self-employed people use the cash method. The IRS says that means you report income in the year you receive it. An unpaid invoice is money you can&rsquo;t spend yet.</li>
<li><b>No tax write-off if it never comes.</b> The IRS says a cash-method taxpayer generally can&rsquo;t take a bad debt deduction for unpaid fees. A business bad debt is deductible only if the amount was already included in your income. For most freelancers, an unpaid invoice was never income, so there&rsquo;s nothing to deduct.</li>
<li><b>Records that don&rsquo;t match.</b> The IRS can generally assess more tax for 3 years after you file. Your invoices and deposits should tell the same story.</li>
</ul>

<h2>Picture this instead</h2>
<p>Invoices go out the day the work is done, with lines the client understands. Reminders go out on a schedule, in your voice. <b>Every Friday you see one short list: who owes what, and how late.</b></p>

<h2>The 3-prompt method for AI invoices and payment reminders</h2>
<p>These prompts work in ChatGPT, Claude, Gemini or Copilot. Before you paste anything, remove bank details, tax ID numbers and client contact details. Our <a href="/ai-accounting/financial-data-safety-ai/">guide to keeping financial data safe with AI</a> lists what to strip.</p>

<h3>1. Write invoice lines a client can approve</h3>
<div class="callout"><b>Prompt to copy:</b><br>
Rewrite these notes as invoice line items for a client. One line per deliverable, with a short plain description, quantity, rate and amount. Do not change any number. Add a total and check that it equals the sum of the lines. Notes: [paste your notes].</div>

<h3>2. Draft a reminder sequence in your voice</h3>
<div class="callout"><b>Prompt to copy:</b><br>
Write four short payment reminder emails for invoice [number], [amount], due [date]. Email 1: three days before the due date, friendly. Email 2: on the due date. Email 3: seven days late, direct but polite. Email 4: 21 days late, firm, and asks for a payment date. Keep each under 90 words. Restate the invoice number, amount and due date in each one. Don&rsquo;t threaten, and don&rsquo;t mention fees or legal action unless I tell you they&rsquo;re in my contract.</div>

<h3>3. Turn your invoice list into an unpaid report</h3>
<div class="callout"><b>Prompt to copy:</b><br>
From the attached invoice list (Invoice, Client, Date sent, Due date, Amount, Date paid), list every unpaid invoice as of [today&rsquo;s date]. Group them as not yet due, 1&ndash;30 days late, 31&ndash;60 days late, and over 60 days late. Show a total for each group and a grand total. Show your math. Don&rsquo;t mark anything paid that has no Date paid.</div>

<div class="callout"><b>Example (made-up data).</b> A freelance copywriter, report run November 20, 2026.<br>
<b>Invoices:</b> #101 Client A $1,200, due Oct 15, paid Oct 14 &middot; #102 Client B $850, due Oct 31, unpaid &middot; #103 Client C $2,000, due Nov 10, unpaid &middot; #104 Client A $600, due Dec 5, unpaid.<br>
<b>Report:</b> not yet due $600 (#104); 1&ndash;30 days late $2,850 (#102 at 20 days, #103 at 10 days). Grand total $3,450.<br>
<b>What went wrong on the first run:</b> the AI put #102 in &ldquo;31&ndash;60 days&rdquo; by counting from the date sent. Fixed by telling it to count days late from the due date.</div>

<h2>How to check AI invoices and reminders before they go out</h2>
<ol>
<li><b>Numbers:</b> every amount, date and invoice number matches your invoice, to the cent.</li>
<li><b>Totals:</b> add the lines yourself or with a SUM formula.</li>
<li><b>Paid status:</b> match each &ldquo;paid&rdquo; invoice to a deposit. Our <a href="/ai-accounting/ai-bank-reconciliation/">AI bank reconciliation guide</a> shows how.</li>
<li><b>Tone:</b> read each reminder out loud. Would you send it to this client?</li>
<li><b>Promises:</b> cut any late fee, discount or deadline the AI added that isn&rsquo;t in your contract.</li>
</ol>

<h2>Can AI send invoices and reminders for me?</h2>
<p>A chat tool drafts; it doesn&rsquo;t track who paid. Many invoicing apps can send scheduled reminders, and you can paste your AI-written text into them. Either way, you stay in charge of what gets sent and what counts as paid.</p>
<p>Keep a copy of every invoice you send. It backs up the income on your return and the deposits in your bank. When payments arrive, sort them with our <a href="/ai-accounting/ai-prompts-categorize-transactions/">AI prompts to categorize transactions</a>.</p>
<p>Not technical? You don&rsquo;t need to be. It&rsquo;s three prompts and a five-point check. Want someone to keep the whole picture current?</p>''',
 'Want your books kept current while you chase new work? At <a href="CTAURL">Computatio</a>, AI does the first pass and an accountant reviews and reconciles every account each month, so you always know what&rsquo;s been paid. Monthly Books is $500 a month.',
 [("IRS: Publication 538, Accounting Periods and Methods","https://www.irs.gov/publications/p538"),
  ("IRS: Topic no. 453, Bad debt deduction","https://www.irs.gov/taxtopics/tc453"),
  ("IRS: Topic no. 305, Recordkeeping","https://www.irs.gov/taxtopics/tc305")],
 "ai-invoices-payment-reminders"),
article("/ai-accounting/ai-excel-google-sheets-bookkeeping/","/ai-accounting/","AI for Accounting",
 "How to use AI in Excel or Google Sheets for bookkeeping",
 "How to use AI in Excel or Google Sheets for bookkeeping",
 "Use AI in Excel or Google Sheets for bookkeeping: build a transaction log, a category rules table and a monthly summary, then check it against your bank.",
 "2026-11-23",
 "Your books live in a spreadsheet. Every month you fight the same formulas, and you&rsquo;re never sure the totals are right.",
 '''<div class="callout"><b>Quick answer.</b> Use AI in Excel or Google Sheets to do three jobs: set up a clean transaction log, write the formulas that categorize and total it, and explain any number you don&rsquo;t trust. Ask for formulas, not answers, so the math stays in your sheet where you can see it. <b>Then tie the totals to your bank statement before you rely on them.</b></div>

<h2>You&rsquo;re stuck writing spreadsheet formulas</h2>
<p>You know what you want: expenses by category, by month. But SUMIFS, lookups and date ranges eat your evening.</p>
<p><b>You end up typing totals by hand, and hand-typed totals break quietly.</b></p>

<h2>And you don&rsquo;t trust the numbers you get</h2>
<p>One month the sheet says you spent $3,100 on supplies. That feels high. You can&rsquo;t tell if it&rsquo;s a bad formula, a duplicated row or a real problem.</p>

<h2>What a shaky spreadsheet costs you</h2>
<ul>
<li><b>Records you may have to defend.</b> The IRS can generally assess more tax for 3 years after you file. That grows to 6 years if you leave out income worth more than 25% of the gross income on your return.</li>
<li><b>Deductions you can&rsquo;t back up.</b> The IRS says expense records should show who you paid, how much, proof of payment, the date, and a description showing it was for the business. A total with no rows behind it shows none of that.</li>
<li><b>Hours at tax time</b> rebuilding a year you could have kept current one month at a time.</li>
</ul>

<h2>Picture this instead</h2>
<p>You paste in the month&rsquo;s bank export. A rules table sorts most rows into categories on its own. A summary tab fills in. <b>You spend your time on the few rows that need a human, not on the formulas.</b></p>

<h2>Is a spreadsheet good enough for bookkeeping?</h2>
<p>For many small businesses, yes. The IRS says you may choose any recordkeeping system suited to your business that clearly shows your income and expenses. Electronic records must meet the same rules as paper ones. The IRS also notes that for most small businesses, the business checking account is the main source for entries in the books.</p>
<p><b>A spreadsheet is fine. A spreadsheet with no receipts and no bank tie-out is not.</b></p>

<h2>The formula-first method: AI bookkeeping in Excel or Google Sheets</h2>
<p>These steps work with the AI built into your spreadsheet or with any chat tool. Before you paste data into a chat, remove account numbers and anything you don&rsquo;t need. Our <a href="/ai-accounting/financial-data-safety-ai/">guide to keeping financial data safe with AI</a> lists what to strip.</p>
<ol>
<li><b>Set up three tabs.</b> &ldquo;Transactions&rdquo; (Date, Description, Amount, Category, Receipt), &ldquo;Rules&rdquo; (Keyword, Category) and &ldquo;Summary&rdquo;.</li>
<li><b>Paste the bank export</b> into Transactions. If dates or amounts look odd, clean them first. Excel users can see our <a href="/ai-accounting/excel-copilot-clean-data-bank-exports/">Excel Copilot clean-data guide</a>.</li>
<li><b>Build your category list once.</b> Use the categories you report on. Our <a href="/ai-accounting/chart-of-accounts-with-ai/">chart of accounts guide</a> helps.</li>
<li><b>Ask the AI for the formulas</b> with the prompt below.</li>
<li><b>Review every row left as &ldquo;Review&rdquo;.</b> Add a rule if the same payee keeps showing up.</li>
<li><b>Check the totals</b> (next section) before you close the month.</li>
</ol>

<div class="callout"><b>Prompt to copy:</b><br>
I keep my books in [Excel / Google Sheets]. Tab &ldquo;Transactions&rdquo; has Date in column A, Description in B, Amount in C (expenses negative, deposits positive) and Category in D. Tab &ldquo;Rules&rdquo; has a keyword in column A and a category in column B. Write a formula for D2 that finds the first keyword in Rules that appears in the description and returns its category, or &ldquo;Review&rdquo; if none match. Then write a formula for the Summary tab that totals each category for a month I type in cell B1. Explain each formula in plain words. Don&rsquo;t calculate totals yourself; I want formulas I can check.</div>

<div class="callout"><b>Example (made-up data).</b> A home cleaning business pastes 62 October transactions.<br>
<b>Rules:</b> &ldquo;HOME DEPOT&rdquo; &rarr; Supplies; &ldquo;SHELL&rdquo; &rarr; Car and truck; &ldquo;ADOBE&rdquo; &rarr; Software; &ldquo;STRIPE&rdquo; &rarr; Sales.<br>
<b>Result:</b> 51 rows categorized by the rules, 11 marked Review. The owner sorts those 11 by hand and adds two new rules.<br>
<b>What went wrong:</b> Supplies showed $3,100. Sorting by amount showed a $1,450 Home Depot charge listed twice because two bank downloads overlapped. After removing the duplicate (checked against the statement), Supplies fell to $1,650.</div>

<h2>How to check AI spreadsheet bookkeeping</h2>
<ol>
<li><b>Bank tie-out:</b> total deposits and total withdrawals in your sheet match the bank statement for the month.</li>
<li><b>Nothing lost:</b> the Summary grand total equals the sum of the Amount column. If not, a row has a blank or misspelled category.</li>
<li><b>Review count is zero</b> before you close the month.</li>
<li><b>Spot-check 5 rows</b> against the statement and a receipt: date, payee, amount.</li>
<li><b>Mixed-use charges:</b> the IRS says you must split expenses like a car between business and personal use. Make sure the sheet records only the business part.</li>
</ol>
<p><b>If a total looks wrong, ask the AI to explain the formula, not to fix the number.</b> Then find the row that moved it. Our <a href="/ai-accounting/ai-bank-reconciliation/">AI bank reconciliation guide</a> walks through the full match.</p>

<h2>What AI in a spreadsheet won&rsquo;t do</h2>
<p>It won&rsquo;t keep your receipts, and it won&rsquo;t know a personal charge from a business one unless you tell it. The IRS says personal, living or family expenses are generally not deductible. You decide what counts, and you stay responsible for your return.</p>
<p>For category ideas, see our <a href="/ai-accounting/ai-prompts-categorize-transactions/">AI prompts to categorize transactions</a>. Not technical? You don&rsquo;t need to be: you copy one prompt and run a five-point check. Want the whole month done for you?</p>''',
 'Rather not live in a spreadsheet? At <a href="CTAURL">Computatio</a>, AI does the first pass on your bank and card data and an accountant reviews and reconciles every account each month. Monthly Books is $500 a month.',
 [("IRS: Topic no. 305, Recordkeeping","https://www.irs.gov/taxtopics/tc305"),
  ("IRS: What kind of records should I keep","https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep"),
  ("IRS: How should I record my business transactions?","https://www.irs.gov/businesses/small-businesses-self-employed/how-should-i-record-my-business-transactions"),
  ("IRS: Small business FAQs, Income &amp; expenses","https://www.irs.gov/faqs/small-business-self-employed-other-business/income-expenses")],
 "ai-excel-google-sheets-bookkeeping"),
article("/ai-accounting/claude-personal-finance-business-costs/","/ai-accounting/","AI for Accounting",
 "Claude Personal Finance: spot business costs",
 "Claude Personal Finance: spot business costs",
 "Use Claude Personal Finance to find business costs and subscriptions paid from personal cards, then record them in your books and check each one.",
 "2026-11-24",
 "You paid for business things with your personal card again. Now they&rsquo;re scattered across three statements, and your books don&rsquo;t show them.",
 '''<div class="callout"><b>Quick answer.</b> As of November 24, 2026, Claude Personal Finance is in beta for Pro, Max and Ultra plans in the US. You link US bank, card, loan and investment accounts through Plaid, and Claude can read up to 24 months of transactions. It can&rsquo;t move money. Ask it to list charges that look like business costs and recurring subscriptions, then <b>check every line against the statement and a receipt before anything goes into your books.</b></div>

<h2>Business costs are hiding on your personal cards</h2>
<p>A software plan here. Printer ink there. A conference ticket you bought on the wrong card because it was the one in your wallet.</p>
<p><b>If it isn&rsquo;t in your books, it&rsquo;s easy to forget at tax time.</b></p>

<h2>And subscriptions renew without you noticing</h2>
<p>Some are business tools you still use. Some you stopped using months ago. On a personal statement, they all blend in with streaming and groceries.</p>

<h2>What it costs to leave them there</h2>
<ul>
<li><b>Records that don&rsquo;t hold up.</b> The IRS says expense records should show who you paid, how much, proof of payment, the date, and a description showing it was for the business. A personal statement line alone shows only part of that.</li>
<li><b>Mixed-up deductions.</b> The IRS says personal, living or family expenses are generally not deductible, and expenses used for both must be split between business and personal use.</li>
<li><b>A long tail of exposure.</b> The IRS can generally assess more tax for 3 years after you file, so these records need to make sense years from now.</li>
</ul>

<h2>Picture this instead</h2>
<p>Once a month you ask one question. Claude lists the charges that look like business costs. <b>You confirm the real ones in ten minutes, attach receipts, and record them in your books.</b></p>

<h2>Who can use Claude Personal Finance?</h2>
<ul>
<li><b>Plans:</b> Pro, Max and Ultra. Not Free, Team or Enterprise, and you need a personal account.</li>
<li><b>Where:</b> US only, US banks only. Anthropic says it&rsquo;s rolling out gradually, so you may not see it yet.</li>
<li><b>Apps:</b> Claude on the web, Claude Desktop, and the iOS and Android apps.</li>
<li><b>Accounts:</b> bank accounts, credit cards, loans, and investment and retirement accounts, linked through Plaid. Plaid handles your bank sign-in, so Claude doesn&rsquo;t see your bank password.</li>
</ul>
<p>Anthropic&rsquo;s help page doesn&rsquo;t say business accounts are supported. This guide is about business costs that landed on personal accounts.</p>

<h2>The monthly sweep: find business costs with Claude Personal Finance</h2>
<ol>
<li><b>Turn it on.</b> Open Personal Finance in the side menu (look under More if you don&rsquo;t see it), select Get started, then Link accounts with Plaid. Choose your bank and only the accounts you need.</li>
<li><b>Pick one month.</b> Work a closed month, so the statement is final.</li>
<li><b>Run the prompt below</b> in the Personal Finance hub.</li>
<li><b>Mark each line</b> business, personal or split.</li>
<li><b>Find the receipt</b> for every business line. No receipt, no entry until you find one. Our <a href="/ai-accounting/ai-receipt-scanning/">AI receipt scanning guide</a> helps.</li>
<li><b>Record it in your books</b> (see the example).</li>
</ol>

<div class="callout"><b>Prompt to copy:</b><br>
Look at my linked card and checking transactions for [month and year]. I run a [type of business]. List every charge that could be a business expense, with date, merchant and amount, and a one-line reason. Make a second list of recurring charges and subscriptions, with how often each one repeats. Mark anything you&rsquo;re unsure of as &ldquo;Ask me.&rdquo; Don&rsquo;t guess categories for tax purposes, and total each list.</div>

<div class="callout"><b>Example (made-up data).</b> A freelance web designer runs the prompt for October 2026 on a personal card.<br>
<b>Claude&rsquo;s list:</b> design software $59.99; cloud storage $9.99; stock-photo plan $29.00; domain renewal $22.00; coworking day pass $35.00; office supply store $48.17 (&ldquo;Ask me&rdquo;). Total $204.15.<br>
<b>Subscriptions flagged:</b> design software, cloud storage, and the stock-photo plan the owner forgot about.<br>
<b>After checking:</b> the office supply charge was school supplies, so it&rsquo;s personal. The stock-photo plan is business but unused, so the owner cancels it. Business total for the books: $155.98.<br>
<b>Entry:</b> each expense goes to its category, and the offset is the owner paying for the business, often recorded as an owner contribution for a sole proprietor. If you have a corporation, ask your bookkeeper how reimbursements should work.</div>

<h2>How to check Claude Personal Finance output</h2>
<ol>
<li><b>Statement match:</b> every line matches the card statement to the cent. Anthropic says balances can be a day or two old, so trust the statement.</li>
<li><b>Totals:</b> add the list yourself or with a SUM formula.</li>
<li><b>Double counts:</b> an account linked through two logins can show up twice. Check for repeated rows.</li>
<li><b>Receipts:</b> one for every business line, saved with your records.</li>
<li><b>Splits:</b> for mixed-use items, record only the business part.</li>
</ol>

<h2>Limits to know before you rely on it</h2>
<ul>
<li><b>Read-only.</b> It can&rsquo;t move, manage or invest money.</li>
<li><b>24 months</b> of transaction history, at most.</li>
<li><b>Not in scheduled tasks, Cowork or Claude Code,</b> and it may not work in a project.</li>
<li><b>Privacy.</b> Anthropic says chats in the Personal Finance hub aren&rsquo;t used to train its models. Plaid handles bank data under its own terms. Read our <a href="/ai-accounting/financial-data-safety-ai/">guide to keeping financial data safe with AI</a> first.</li>
</ul>
<p>It doesn&rsquo;t replace a separate business account. The IRS calls separate business and personal accounts a good idea because they make records easier. Our <a href="/ai-accounting/separate-business-personal-expenses-ai/">guide to separating business and personal expenses</a> shows how. For subscriptions, see <a href="/ai-accounting/ai-duplicate-charges-subscriptions/">how to spot duplicate charges and subscription creep</a>.</p>
<p>Finding the costs is step one. Want them recorded and reconciled every month?</p>''',
 'Want the sweep done for you? At <a href="CTAURL">Computatio</a>, AI does the first pass on your bank and card data and an accountant reviews and reconciles every account each month. Monthly Books is $500 a month.',
 [("Anthropic: Use Personal Finance in Claude","https://support.claude.com/en/articles/18185620-use-personal-finance-in-claude"),
  ("IRS: Small business FAQs, Income &amp; expenses","https://www.irs.gov/faqs/small-business-self-employed-other-business/income-expenses"),
  ("IRS: What kind of records should I keep","https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep"),
  ("IRS: Topic no. 305, Recordkeeping","https://www.irs.gov/taxtopics/tc305")],
 "claude-personal-finance-business-costs"),
article("/bookkeeping/year-end-bookkeeping-checklist-ai/","/bookkeeping/","Bookkeeping",
 "Year-end bookkeeping checklist with AI prompts",
 "Year-end bookkeeping checklist with AI prompts",
 "A year-end bookkeeping checklist for small businesses: 7 steps to close 2026, an AI prompt for each, and the January deadlines to plan for.",
 "2026-11-25",
 "December is here, and your books are a few months behind. You know January brings forms and deadlines, but you&rsquo;re not sure what to do first.",
 '''<div class="callout"><b>Quick answer.</b> A year-end bookkeeping checklist has 7 steps: reconcile every account through December 31, clear uncategorized items, match receipts, list contractors you paid, review assets, compare the year to last year, and save the records. Use AI to sort, compare and draft lists, one prompt per step. <b>Plan for two January dates: the Q4 estimated payment is due January 15, 2027, and Form 1099-NEC must be filed with the IRS by January 31, 2027.</b></div>

<h2>Your books are behind, and the year is ending</h2>
<p>A few months slipped by. Now there&rsquo;s a pile of uncategorized charges, a stack of receipts, and a tax deadline coming.</p>
<p><b>The longer you wait, the harder each month is to rebuild.</b></p>

<h2>And you don&rsquo;t know what &ldquo;done&rdquo; looks like</h2>
<p>Is it enough to have every charge in a category? Do you need to count anything? Which contractors need a form? Without a list, year-end turns into guesswork.</p>

<h2>What a messy year-end costs you</h2>
<ul>
<li><b>Missed forms.</b> For payments made after December 31, 2025, the IRS threshold for reporting nonemployee pay on Form 1099-NEC is $2,000 (it was $600). You must file the form with the IRS on or before January 31.</li>
<li><b>Missed payments.</b> The fourth 2026 estimated tax payment, covering September through December, is due January 15, 2027.</li>
<li><b>Weak records.</b> The IRS says expense records should show who you paid, how much, proof of payment, the date, and a description showing it was for the business. A bank line alone often isn&rsquo;t enough.</li>
<li><b>A long tail.</b> The IRS can generally assess more tax for 3 years after you file, or 6 years if you leave out income worth more than 25% of the gross income on your return.</li>
</ul>

<h2>Picture this instead</h2>
<p>It&rsquo;s early January. Every account ties to its December statement. Your contractor list is ready. <b>You hand your tax preparer clean numbers instead of a shoebox.</b></p>

<h2>The 7-step year-end bookkeeping checklist</h2>
<p>Work the steps in order. Each one has a prompt you can paste into any AI chat tool. Before you paste data, remove account numbers and anything you don&rsquo;t need. Our <a href="/ai-accounting/financial-data-safety-ai/">guide to keeping financial data safe with AI</a> lists what to strip.</p>
<ol>
<li><b>Reconcile every account through December 31.</b> Bank, credit cards, loans and payment apps. Your ending balance in the books must equal the statement. Our <a href="/ai-accounting/ai-bank-reconciliation/">AI bank reconciliation guide</a> walks through the match.</li>
<li><b>Clear the &ldquo;uncategorized&rdquo; pile.</b> Every transaction gets a category, or a note saying why it&rsquo;s personal.</li>
<li><b>Match receipts to expenses.</b> Flag any business expense with no receipt or invoice, and find it now while you still remember.</li>
<li><b>List the contractors you paid.</b> Total 2026 payments per person for services. Leave out payments made by credit card or through payment apps: the IRS says those are reported on Form 1099-K by the payment company, not on Form 1099-NEC.</li>
<li><b>Review assets.</b> For equipment you bought or sold, keep records of when and how you got it, what you paid, improvements, how you used it, and when and how you got rid of it.</li>
<li><b>Compare 2026 to 2025.</b> Big jumps or drops by category are where mistakes hide.</li>
<li><b>Save the year.</b> Export reports and statements to one folder. The IRS says electronic records must meet the same rules as paper ones.</li>
</ol>

<div class="callout"><b>Prompts to copy, one per step:</b><br>
<b>Step 2:</b> Here are my uncategorized transactions for 2026 (date, payee, amount). I run a [type of business]. Suggest a category from my list [paste categories] for each one, and mark anything that could be personal as &ldquo;Ask me.&rdquo; Don&rsquo;t guess.<br>
<b>Step 3:</b> Here is my list of 2026 expenses and a list of receipt file names. List every expense over $[amount] with no matching receipt.<br>
<b>Step 4:</b> Here are my 2026 payments to people and companies, with payment method. Total them by payee. Put card and payment-app payments in a separate list. Show the math.<br>
<b>Step 6:</b> Here are my 2025 and 2026 totals by category. List every category that changed by more than 20% and suggest one question I should ask about each. Don&rsquo;t explain the change for me.</div>

<div class="callout"><b>Example (made-up data).</b> A solo marketing consultant runs step 4 on 2026 payments.<br>
<b>AI&rsquo;s list:</b> designer, $3,400 by bank transfer; copy editor, $1,850 by bank transfer; video editor, $2,600 by payment app.<br>
<b>After checking:</b> the designer is over $2,000, so a 1099-NEC is likely needed. The copy editor is under $2,000. The video editor was paid through an app, so that payment belongs on the app&rsquo;s 1099-K, not the consultant&rsquo;s 1099-NEC.<br>
<b>What went wrong:</b> the AI first listed the designer at $3,900. One $500 payment was a refund the designer sent back. The owner caught it by checking the bank statement.</div>

<h2>How to check your year-end bookkeeping</h2>
<ol>
<li><b>Statement tie-out:</b> every account&rsquo;s December 31 balance in the books equals the statement.</li>
<li><b>Zero left:</b> no uncategorized or &ldquo;Ask me&rdquo; items.</li>
<li><b>Math check:</b> add up AI totals yourself or with a SUM formula. Never copy an AI total straight into a tax form.</li>
<li><b>Spot-check 5 expenses</b> against the receipt and the statement.</li>
<li><b>Contractor check:</b> each payee total matches the bank or card records.</li>
</ol>
<p><b>AI drafts the lists. You confirm every number.</b> AI doesn&rsquo;t replace reconciling or keeping receipts, and you stay responsible for your return.</p>

<h2>What deadlines follow the year-end close?</h2>
<ul>
<li><b>January 15, 2027:</b> fourth 2026 estimated tax payment. See our <a href="/estimated-taxes/q4-estimated-payment-january-15-2027/">Q4 estimated payment checklist</a>.</li>
<li><b>January 31, 2027:</b> file Form 1099-NEC with the IRS. See <a href="/deductions/1099-nec-2000-threshold/">the new $2,000 1099-NEC threshold, explained</a>.</li>
<li><b>Keep records:</b> generally 3 years after you file. If you have employees, keep employment tax records at least 4 years after the tax is due or paid, whichever is later.</li>
</ul>
<div class="callout"><b>State note.</b> California splits estimated tax unevenly: 30% of the year&rsquo;s estimate in April, 40% in June, nothing in September, and the last 30% on January 15, 2027. If you file your 2026 California return by January 31, 2027 and pay the full balance, you can skip that last payment. Other states have their own schedules.</div>

<h2>Behind on more than a few months?</h2>
<p>If whole months are missing, catch those up first. Our <a href="/ai-accounting/catch-up-bookkeeping-with-ai/">guide to catch-up bookkeeping with AI</a> shows how, and <a href="/ai-accounting/read-profit-and-loss-with-ai/">reading your profit and loss with AI</a> helps with step 6. Next year, a <a href="/bookkeeping/monthly-close-checklist-ai/">monthly close checklist</a> keeps December short.</p>
<p>Not technical? You don&rsquo;t need to be: one prompt per step, and a five-point check. Rather hand the whole year off?</p>''',
 'Want a clean year-end without the work? At <a href="CTAURL">Computatio</a>, AI does the first pass on your bank and card data and an accountant reviews and reconciles every account each month. Monthly Books is $500 a month.',
 [("IRS: Instructions for Forms 1099-MISC and 1099-NEC (12/2026)","https://www.irs.gov/instructions/i1099mec"),
  ("IRS: Estimated tax FAQs","https://www.irs.gov/faqs/estimated-tax"),
  ("IRS: Topic no. 305, Recordkeeping","https://www.irs.gov/taxtopics/tc305"),
  ("IRS: What kind of records should I keep","https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep"),
  ("California FTB: 2026 Instructions for Form 540-ES","https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.html")],
 "year-end-bookkeeping-checklist-ai"),
article("/ai-accounting/find-missed-deductions-with-ai/","/ai-accounting/","AI for Accounting",
 "How to use AI to find missed deductions, and verify them",
 "How to use AI to find missed deductions, and verify them",
 "Use AI to find missed business deductions in your bank and card data, then verify each one against IRS rules and receipts before you claim it.",
 "2026-11-26",
 "You paid for software, mileage and a home office all year. You&rsquo;re not sure all of it made it onto your return.",
 '''<div class="callout"><b>Quick answer.</b> To find missed deductions with AI, export a year of bank and card transactions, ask the AI to list business-looking charges you haven&rsquo;t categorized, and compare them to your books. Then verify each one: it must be a business cost, you need a receipt, and mixed-use items must be split. <b>AI finds candidates. You decide what you can claim.</b></div>

<h2>You think you&rsquo;re missing deductions</h2>
<p>Business costs hide in personal accounts. A software plan on your personal card. Parking at a client meeting. A phone you use for both.</p>
<p><b>A cost you never recorded can&rsquo;t reduce your tax.</b></p>

<h2>And you&rsquo;re afraid to claim the wrong ones</h2>
<p>The internet is full of &ldquo;write off everything&rdquo; advice. You don&rsquo;t want to claim groceries and hope. So you leave real costs out instead.</p>

<h2>What missed deductions cost you</h2>
<ul>
<li><b>More self-employment tax.</b> Self-employment tax is 15.3% (12.4% Social Security plus 2.9% Medicare) once your net earnings reach $400. Every real expense you skip leaves your net earnings, and that tax, higher.</li>
<li><b>Lost money from past years.</b> To claim a refund on an amended return, the IRS says you must file within 3 years after you filed the original return or 2 years after you paid the tax, whichever is later.</li>
<li><b>Risk the other way.</b> The IRS says personal, living or family expenses are generally not deductible. Claiming them because a tool suggested it is still your mistake.</li>
</ul>

<h2>Picture this instead</h2>
<p>It&rsquo;s January. You have a short list of extra business costs you found in your own data. Each one has a receipt, a business reason and a category. <b>You hand your preparer facts, not guesses.</b></p>

<h2>The find-and-verify method for missed deductions with AI</h2>
<p>This works in any AI chat tool. Before you paste anything, remove account numbers and anything you don&rsquo;t need. Our <a href="/ai-accounting/financial-data-safety-ai/">guide to keeping financial data safe with AI</a> lists what to strip.</p>
<ol>
<li><b>Export a full year.</b> Download 12 months of transactions from every account you might have used for business, including personal cards. Keep date, payee and amount.</li>
<li><b>Export your books.</b> Pull the same year&rsquo;s categorized expenses from your bookkeeping tool or spreadsheet.</li>
<li><b>Ask the AI to find candidates.</b> Use the first prompt below. It compares the two lists and flags business-looking charges missing from your books.</li>
<li><b>Ask the AI to check common gaps.</b> Use the second prompt. It asks you questions instead of assuming.</li>
<li><b>Verify every candidate.</b> Run the checks in the next section before anything goes in your books.</li>
<li><b>Record what passes.</b> Add each verified expense to your books with its category and a note. Our <a href="/ai-accounting/ai-prompts-categorize-transactions/">prompts to categorize transactions</a> help here.</li>
</ol>

<div class="callout"><b>Prompt 1: find candidates.</b><br>
I run a [type of business]. List A is every transaction from my bank and card accounts for [year] (date, payee, amount). List B is the expenses already in my books. Find charges in List A that are not in List B and could be business costs for my kind of business. For each one, give the date, payee, amount, a possible category, and one question I must answer to confirm it&rsquo;s business. Don&rsquo;t decide for me. Mark anything that looks personal as &ldquo;Likely personal.&rdquo;</div>

<div class="callout"><b>Prompt 2: check common gaps.</b><br>
Ask me yes-or-no questions, one at a time, about costs self-employed people often forget: business driving, a home office, software and subscriptions, phone and internet, bank and payment fees, supplies, and professional fees. After each &ldquo;yes,&rdquo; tell me what record I need to support it. Don&rsquo;t estimate amounts.</div>

<div class="callout"><b>Example (made-up data).</b> A freelance designer runs Prompt 1 on 2026 data.<br>
<b>AI&rsquo;s candidates:</b> a design-font subscription, $180 on a personal card; parking near a client office, $42; a streaming service, $96; a laptop stand, $65.<br>
<b>After checking:</b> the font plan is used only for client work and has an emailed receipt, so it goes in the books. Parking matches a client meeting on her calendar. The laptop stand has a receipt and sits on her work desk.<br>
<b>What she rejected:</b> the streaming service. The AI called it &ldquo;research.&rdquo; She watches it for fun, so it&rsquo;s personal.</div>

<h2>How to verify a deduction AI found</h2>
<p>Run each candidate through these checks. If it fails one, leave it out.</p>
<ol>
<li><b>Is it a business cost?</b> It must be a cost of running your business. The IRS says personal, living or family expenses generally aren&rsquo;t deductible.</li>
<li><b>Do you have proof?</b> Find the receipt or invoice and the bank or card line. No proof, no claim.</li>
<li><b>Is it mixed use?</b> The IRS says when an expense like your vehicle is for both business and personal use, you must divide it between the two. Claim only the business part.</li>
<li><b>Did you already claim it?</b> Search your books for the same amount and date. AI lists often repeat a charge that was recorded under a different name.</li>
<li><b>Check the math yourself.</b> Add totals with a SUM formula. Never copy an AI total onto a tax form.</li>
</ol>
<p><b>AI finds candidates. You confirm every one.</b> AI doesn&rsquo;t replace receipts or reconciling, and you stay responsible for your return.</p>

<h2>Which deductions do self-employed people miss most?</h2>
<p>These are common places to look. Each has its own rules, so check them before you claim.</p>
<ul>
<li><b>Business driving.</b> For 2026, the IRS business standard mileage rate is 72.5 cents per mile. You need a log of business trips. See our <a href="/ai-accounting/ai-mileage-logs/">AI mileage log guide</a>.</li>
<li><b>Home office.</b> The space must be used regularly and exclusively for business, and generally be your principal place of business. The IRS simplified method is $5 per square foot of the business space, up to 300 square feet. The regular method uses Form 8829.</li>
<li><b>Half of self-employment tax.</b> When figuring adjusted gross income, you can deduct one-half of your self-employment tax. Tax software usually figures it, but check it&rsquo;s there.</li>
<li><b>Costs on the wrong card.</b> Business costs paid from a personal account are easy to miss. Our <a href="/ai-accounting/separate-business-personal-expenses-ai/">guide to separating business and personal expenses</a> helps stop this next year.</li>
</ul>
<div class="callout"><b>State note.</b> Your state return may not follow every federal rule. Before claiming a deduction on a state return, including in California, check your state tax agency&rsquo;s instructions.</div>

<h2>What if you find deductions from a past year?</h2>
<p>If you missed a real deduction on a return you already filed, the fix is an amended return, Form 1040-X. Watch the refund window above. Bring your verified list and receipts to whoever prepares your return. Our <a href="/ai-accounting/tax-appointment-prep-with-ai/">guide to preparing for your tax appointment with AI</a> shows how to package it.</p>
<p>Not technical? You don&rsquo;t need to be: two prompts and a five-point check. Rather have someone else check the list and file?</p>''',
 'Want a return built on verified deductions? At <a href="CTAURL">Computatio</a>, we prepare returns from your records and check each deduction against them. Simple Return $350, Self-Employed Return $600.',
 [("IRS: Small business FAQ, income and expenses","https://www.irs.gov/faqs/small-business-self-employed-other-business/income-expenses"),
  ("IRS: 2026 business standard mileage rate","https://www.irs.gov/newsroom/irs-sets-2026-business-standard-mileage-rate-at-725-cents-per-mile-up-25-cents"),
  ("IRS: Topic no. 509, Business use of home","https://www.irs.gov/taxtopics/tc509"),
  ("IRS: Topic no. 554, Self-employment tax","https://www.irs.gov/taxtopics/tc554"),
  ("IRS: Topic no. 308, Amended returns","https://www.irs.gov/taxtopics/tc308")],
 "find-missed-deductions-with-ai"),
article("/deductions/business-meal-deduction-ai/","/deductions/","Deductions",
 "Business meal deduction: track meals with AI",
 "Business meal deduction: track meals with AI",
 "The business meal deduction is generally 50%. Use AI to sort meal charges, log who and why, and catch entertainment before it lands in your books.",
 "2026-11-27",
 "You buy a client lunch, pay with your card and move on. In April you stare at a pile of restaurant charges and can&rsquo;t remember which ones were business.",
 '''<div class="callout"><b>Quick answer.</b> For 2025 returns, the IRS says you can generally deduct only <b>50%</b> of business meal costs, including tax and tip. You (or your employee) must be at the meal, it can&rsquo;t be lavish, and it must be with a business contact such as a client or customer. Entertainment isn&rsquo;t deductible. <b>AI can sort your restaurant charges and draft the log. You confirm every meal.</b></div>

<h2>Your restaurant charges are a mystery</h2>
<p>Coffee with a prospect. A team lunch. A Friday dinner with your family. On a card statement they all look the same.</p>
<p><b>A meal you can&rsquo;t explain is a meal you can&rsquo;t defend.</b></p>

<h2>And the business meal rules feel fuzzy</h2>
<p>Is a client golf outing a meal? Is the full bill deductible or half? Old articles still say 100%. That was a temporary rule for restaurant meals paid in 2021 and 2022, and it&rsquo;s over.</p>

<h2>What sloppy meal records cost you</h2>
<ul>
<li><b>The wrong amount.</b> Record a meal at full cost on your return and you overstate the deduction. The 50% limit applies to the meal, the tax and the tip.</li>
<li><b>Entertainment mixed in.</b> The IRS says expenses for entertainment, amusement or recreation are no longer deductible. Food at a game or show counts only if it was bought separately or listed separately on the bill.</li>
<li><b>No proof when asked.</b> The IRS generally wants documentary evidence, such as receipts, for expenses of $75 or more. And it says records made at or near the time carry more weight than notes made later.</li>
</ul>

<h2>Picture this instead</h2>
<p>Every restaurant charge in your books has a category, a name and a reason. Personal meals sit in owner draws. Client meals sit in their own &ldquo;Meals&rdquo; account. <b>At tax time, your total is one number you trust.</b></p>

<h2>The 3-pass meal log method with AI</h2>
<p>This works in ChatGPT, Claude, Gemini or Copilot. Before you paste, remove card numbers and anything you don&rsquo;t need. Our <a href="/ai-accounting/financial-data-safety-ai/">guide to financial data safety with AI</a> lists what to strip.</p>
<ol>
<li><b>Pass 1: pull the restaurant charges.</b> Export a month of bank and card transactions (date, payee, amount). Ask the AI to list only food and drink charges.</li>
<li><b>Pass 2: sort them.</b> The AI asks you about each one and drafts a log line. It never guesses business purpose.</li>
<li><b>Pass 3: check and record.</b> Match each line to a receipt and your calendar. Then record it in your books.</li>
</ol>

<div class="callout"><b>Prompt you can copy:</b><br>
&ldquo;Below are my business and personal card transactions for [month]. List only charges at restaurants, cafes, bars or food delivery. For each one, ask me: was this business or personal? If business, who was there and what business did we discuss? Was it tied to entertainment, like a game or show? Then build a table: date, payee, amount, who was present, business purpose, receipt yes/no, and a category of Meals, Entertainment (not deductible), or Personal. Don&rsquo;t fill in a purpose I didn&rsquo;t give you. Flag any charge of $75 or more without a receipt.&rdquo;</div>

<div class="callout"><b>Example (made-up data).</b> A freelance web designer runs the prompt on October charges.<br>
Oct 3 &middot; CORNER CAFE &middot; $18.40 &rarr; Meals &middot; with prospect J. Lee, website quote &middot; receipt yes<br>
Oct 9 &middot; HARBOR GRILL &middot; $142.75 &rarr; Meals &middot; with client A. Park, redesign kickoff &middot; <b>flagged: no receipt, $75 or more</b><br>
Oct 17 &middot; STADIUM CONCESSIONS &middot; $36.00 &rarr; Entertainment (not deductible) &middot; snacks at a game with a client, not billed separately from the tickets<br>
Oct 24 &middot; PIZZA PLACE &middot; $54.10 &rarr; Personal &middot; family dinner<br>
<b>What she did next:</b> asked Harbor Grill for a copy of the receipt, moved the pizza to owner draws, and kept the stadium charge out of Meals.</div>

<h2>How to check the AI&rsquo;s meal log</h2>
<ol>
<li><b>Match every line to the statement.</b> Same date, same payee, same amount. AI sometimes merges or repeats charges.</li>
<li><b>Match the receipt.</b> The IRS says a restaurant receipt should show the restaurant&rsquo;s name and location, the number of people served, and the date and amount.</li>
<li><b>Check the purpose came from you.</b> If the AI wrote a reason you never gave, delete it.</li>
<li><b>Record the full cost.</b> Your books hold what you paid. The 50% limit is applied on your return, not by cutting the expense in half in your books.</li>
<li><b>Add the total yourself.</b> Use a SUM formula on the Meals account. Don&rsquo;t copy an AI total onto a tax form.</li>
</ol>
<p><b>AI drafts the log. You supply the facts and the proof.</b> It doesn&rsquo;t replace receipts, reconciling or your responsibility for your return.</p>

<h2>Which business meals are deductible?</h2>
<p>Per the IRS 2025 guidance, a business meal is generally deductible at 50% when:</p>
<ul>
<li>It&rsquo;s an ordinary and necessary business cost.</li>
<li>You or your employee is present.</li>
<li>It isn&rsquo;t lavish or extravagant (reasonable for the facts).</li>
<li>It&rsquo;s with a current or potential customer, client, consultant or similar business contact.</li>
</ul>
<p>Meals while traveling away from home overnight for business also fall under the 50% limit. Transportation to and from a meal isn&rsquo;t part of the meal&rsquo;s cost.</p>

<h2>Are any business meals fully deductible?</h2>
<p>The IRS lists exceptions to the 50% limit. A few that come up for small businesses:</p>
<table>
<tr><th>Situation</th><th>Rule (2025 IRS guidance)</th></tr>
<tr><td>Holiday party or summer picnic for employees</td><td>Not subject to the 50% limit</td></tr>
<tr><td>You sell meals to the public</td><td>Not subject to the 50% limit</td></tr>
<tr><td>Meals treated as wages to an employee</td><td>Not subject to the 50% limit</td></tr>
<tr><td>Workers under Department of Transportation hours-of-service limits</td><td>80% instead of 50%</td></tr>
</table>
<p>Exceptions have conditions. Read the Pub. 463 section before you rely on one.</p>

<h2>Where do meals go on Schedule C?</h2>
<p>Sole proprietors put deductible business meals on Schedule C, line 24b, separate from travel on line 24a. Entertainment goes on neither line. Keep a separate Meals account in your books so the limit is easy to apply. Our <a href="/ai-accounting/chart-of-accounts-with-ai/">chart of accounts guide</a> shows how, and our <a href="/ai-accounting/ai-prompts-categorize-transactions/">transaction categorizing prompts</a> already include a Meals category.</p>

<div class="callout"><b>State note.</b> States don&rsquo;t always follow federal rules. California, for example, didn&rsquo;t adopt the temporary federal 100% restaurant meal deduction for 2021 and 2022. Check your state tax agency&rsquo;s instructions before you file.</div>

<h2>Make it a monthly habit</h2>
<p>Run the prompt once a month, not once a year. Snap each receipt the same day and note who you met, as our <a href="/ai-accounting/ai-receipt-scanning/">AI receipt scanning guide</a> shows. Fifteen minutes a month beats a weekend of guessing in April.</p>
<p>Not technical? If you can export a statement and paste it, you can do this. Rather have someone else keep the log for you?</p>''',
 'Want your meals and every other expense categorized and checked each month? <a href="CTAURL">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.',
 [("IRS: Publication 463 (2025), Travel, Gift, and Car Expenses","https://www.irs.gov/publications/p463"),
  ("IRS: Instructions for Schedule C (Form 1040) (2025)","https://www.irs.gov/instructions/i1040sc"),
  ("IRS: Notice 2021-25, temporary 100% deduction for business meals","https://www.irs.gov/pub/irs-drop/n-21-25.pdf"),
  ("California FTB: 2021 Instructions for Schedule CA (540NR)","https://www.ftb.ca.gov/forms/2021/2021-540nr-ca-instructions.html")],
 "business-meal-deduction-ai"),
article("/deductions/1099-nec-2000-threshold/","/deductions/","Deductions",
 "The new $2,000 1099-NEC threshold for 2026, explained",
 "The new $2,000 1099-NEC threshold for 2026, explained",
 "The 1099-NEC threshold is $2,000 for payments made in 2026 (it was $600). Who gets a form, who doesn't, the due date, and an AI prompt to build your list.",
 "2026-11-30",
 "You paid a few freelancers this year. Some got $800, some got $5,000. Now you&rsquo;re not sure who needs a 1099-NEC, because the old $600 rule doesn&rsquo;t apply anymore.",
 '''<div class="callout"><b>Quick answer.</b> For payments made after December 31, 2025, the IRS says you file Form 1099-NEC for a non-employee you paid <b>$2,000 or more</b> for services in your trade or business. For earlier payments it was $600. The forms for 2026 payments are due to the IRS and to the contractor by January 31; because January 31, 2027 is a Sunday, that becomes Monday, February 1, 2027. Payments by credit card or a payment app are reported on Form 1099-K instead, not by you.</div>

<h2>The 1099-NEC threshold changed, and your old list is wrong</h2>
<p>Last January you sent a form to everyone you paid $600 or more. If you use the same list this year, you&rsquo;ll send forms you don&rsquo;t owe.</p>
<p><b>For 2026 payments, the line is $2,000, not $600.</b></p>

<h2>You don&rsquo;t know who you paid, or how</h2>
<p>The second problem is the data. Some contractors got a check. Some got a bank transfer. Some got paid through a card or an app. Those payment methods are treated differently, and your bank feed doesn&rsquo;t label them.</p>

<h2>What it costs to guess</h2>
<ul>
<li><b>Forms you didn&rsquo;t owe.</b> Under the new threshold, a contractor you paid $1,500 in 2026 generally doesn&rsquo;t get a 1099-NEC. Sending one anyway is wasted time and a confused contractor.</li>
<li><b>Double reporting.</b> The IRS says payments made by credit card, payment card or certain third-party networks are reported on Form 1099-K by the payment company, and aren&rsquo;t reported on your 1099-NEC.</li>
<li><b>A missed form.</b> Totals hide in a year of small payments. Twelve monthly $200 payments add up to $2,400, which is over the line.</li>
</ul>

<h2>Picture this instead</h2>
<p>It&rsquo;s early January. You have one table: every contractor, how you paid them, the 2026 total and a yes or no for a 1099-NEC. <b>The yes list is short, and every number ties to your books.</b> You file in an afternoon and move on.</p>

<h2>Who gets a 1099-NEC for 2026?</h2>
<p>Per the IRS instructions for Forms 1099-MISC and 1099-NEC (Rev. December 2026), you generally file when all of these are true:</p>
<ul>
<li>You paid the person for services, not as an employee.</li>
<li>You paid in the course of your trade or business. Personal payments aren&rsquo;t reportable.</li>
<li>You paid a total of $2,000 or more in the year.</li>
<li>You paid by cash, check or direct bank transfer, not by card or a payment app.</li>
<li>The payee isn&rsquo;t a corporation. Payments to corporations, including LLCs taxed as C or S corporations, generally aren&rsquo;t reported. Legal fees are the exception: fees paid to attorneys are reported even if the firm is a corporation.</li>
</ul>
<p>Payments for merchandise, freight, storage and similar items aren&rsquo;t reported either.</p>

<h2>Other 1099 thresholds for 2026</h2>
<table>
<tr><th>Payment</th><th>Report when (2026 IRS instructions)</th></tr>
<tr><td>Services by a non-employee (1099-NEC)</td><td>$2,000 or more</td></tr>
<tr><td>Rents, other income (1099-MISC)</td><td>$2,000 or more</td></tr>
<tr><td>Royalties (1099-MISC)</td><td>At least $10</td></tr>
<tr><td>Gross proceeds paid to an attorney (1099-MISC)</td><td>$600 or more</td></tr>
<tr><td>Sales of consumer products for resale (direct sales)</td><td>$5,000 or more</td></tr>
</table>
<p>The IRS says the $2,000 minimum also applies to backup withholding, and that it may be adjusted for inflation starting in 2027. Check the new figure each year.</p>

<h2>The contractor-list method: build your 1099-NEC list with AI</h2>
<p>This works in ChatGPT, Claude, Gemini or Copilot. You don&rsquo;t need to be technical. Before you paste anything, remove account numbers and tax ID numbers. Our <a href="/ai-accounting/financial-data-safety-ai/">guide to financial data safety with AI</a> lists what to strip.</p>
<ol>
<li><b>Export 2026 payments.</b> Pull every payment from your contract labor and professional fees accounts, January through December. Include date, payee, amount and payment method. If you haven&rsquo;t categorized yet, start with our <a href="/ai-accounting/ai-prompts-categorize-transactions/">transaction categorizing prompts</a>.</li>
<li><b>Run the prompt below.</b> The AI totals by payee and sorts each one into yes, no or check.</li>
<li><b>Check every line yourself</b> (next section).</li>
<li><b>Collect missing details.</b> For each yes, confirm you have the contractor&rsquo;s legal name, address and taxpayer ID number before January.</li>
<li><b>File.</b> Our guide to <a href="/deductions/send-1099-nec-by-january-31/">sending 1099-NECs by January 31</a> walks through filing, and our <a href="/ai-accounting/irs-iris-1099-e-filing-fire-retiring/">IRIS e-filing guide</a> covers the IRS&rsquo;s free online portal.</li>
</ol>

<div class="callout"><b>Prompt you can copy:</b><br>
&ldquo;Below are my business payments to contractors and service providers for 2026 (date, payee, amount, payment method). Total the payments by payee, split into two columns: paid by card or payment app, and paid by cash, check or bank transfer. Then add a column &lsquo;1099-NEC?&rsquo; using these rules: Yes if the cash/check/bank transfer total is $2,000 or more; No if it&rsquo;s under $2,000; Check if the payee might be a corporation, an attorney, a seller of goods, or if the payment method is unknown. Don&rsquo;t guess entity types. List every payee, even the No ones, and show the grand total of all payments.&rdquo;</div>

<div class="callout"><b>Example (made-up data).</b> A small marketing studio runs the prompt on 2026 payments.<br>
Rivera Design &middot; $4,200 bank transfer &rarr; <b>Yes</b><br>
K. Osei, copywriter &middot; $1,750 check &rarr; No (under $2,000; under the old $600 rule this would have been a yes)<br>
Pixel Labs &middot; $3,000 paid by card &rarr; No (card payments go on 1099-K)<br>
M. Chen &middot; 12 payments of $200 by bank transfer, $2,400 total &rarr; <b>Yes</b><br>
Hart Law Group &middot; $2,500 check &rarr; <b>Check</b> (attorney fees are reported even for corporations)<br>
<b>What the owner did next:</b> confirmed Hart Law Group is a law firm, added it to the yes list, and matched the grand total to the contract labor and legal fees accounts.</div>

<h2>How to check the AI&rsquo;s 1099 list</h2>
<ol>
<li><b>Tie the grand total to your books.</b> The AI&rsquo;s total should equal your contract labor and professional fees accounts for 2026. If it doesn&rsquo;t, something was dropped or doubled.</li>
<li><b>Re-add the near misses.</b> Re-total any payee between $1,500 and $2,500 yourself with a SUM formula.</li>
<li><b>Confirm payment method from the statement,</b> not from memory. One card payment mixed into transfers changes the math.</li>
<li><b>Resolve every &ldquo;Check&rdquo; line.</b> Ask the contractor if you&rsquo;re unsure whether they&rsquo;re a corporation.</li>
</ol>
<p><b>AI sorts and totals. You confirm the facts and own the filing.</b> It doesn&rsquo;t replace reconciling your accounts or keeping records.</p>

<h2>What if you&rsquo;re the contractor?</h2>
<p>You may get fewer 1099-NECs for 2026. That doesn&rsquo;t change what you report. The IRS says all income is taxable unless the law says otherwise, even without a form. For payment apps and marketplaces, the IRS says a Form 1099-K is generally required only when payments exceed $20,000 and there are more than 200 transactions. Card payments have no minimum. Track every payment in your own books.</p>

<h2>Do I have to e-file my 1099-NECs?</h2>
<p>If you file 10 or more information returns in total (1099s, W-2s and others combined), the IRS requires you to file them electronically. Fewer than 10, you can file on paper or online.</p>

<div class="callout"><b>State note.</b> States can have their own rules. In California, the Employment Development Department (EDD) separately requires many businesses to report independent contractors on Form DE 542 within 20 days. That applies when you must file a federal 1099-NEC or 1099-MISC for the services, you pay or contract for $600 or more in the year, and the contractor is an individual, sole proprietor or single-member LLC. When we checked on November 30, 2026, the EDD page still showed $600. Check it before you rely on it.</div>

<h2>Get your list ready in December</h2>
<p>Build the list now, while you can still ask contractors for missing details. The <a href="/bookkeeping/year-end-bookkeeping-checklist-ai/">year-end bookkeeping checklist</a> puts it in order with the rest of your year-end work. Rather have the list built for you?</p>''',
 'Want contractor payments tracked all year, so your 1099 list is ready in January? <a href="CTAURL">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.',
 [("IRS: Instructions for Forms 1099-MISC and 1099-NEC (Rev. December 2026)","https://www.irs.gov/pub/irs-pdf/i1099mec.pdf"),
  ("IRS: Form 1099-NEC and independent contractors","https://www.irs.gov/faqs/small-business-self-employed-other-business/form-1099-nec-independent-contractors/form-1099-nec-independent-contractors"),
  ("IRS: Form 1099-K FAQs, general information","https://www.irs.gov/newsroom/form-1099-k-faqs-general-information"),
  ("California EDD: Independent contractor reporting","https://edd.ca.gov/en/payroll_taxes/independent_contractor_reporting/")],
 "1099-nec-2000-threshold"),
article("/deductions/home-office-deduction-ai/","/deductions/","Deductions",
 "Home office deduction: measure and document it with AI",
 "Home office deduction: measure and document it with AI",
 "Home office deduction rules for the self-employed: regular and exclusive use, the $5 simplified method vs Form 8829, and AI prompts to document it.",
 "2026-12-04",
 "You run your business from a spare room. You&rsquo;ve heard the home office deduction is a red flag, so you&rsquo;ve never claimed it.",
 '''<div class="callout"><b>Quick answer.</b> If you&rsquo;re self-employed, you can deduct a home office when part of your home is used regularly and exclusively for business and it&rsquo;s your principal place of business. The IRS gives two ways to figure it: the simplified method, $5 per square foot for up to 300 square feet, or the regular method on Form 8829, which uses your actual home costs. <b>AI can measure, compare and document. The rules decide if you qualify.</b></div>

<h2>You&rsquo;re not sure your home office counts</h2>
<p>Your desk is in the guest room. Sometimes guests sleep there. You also take calls at the kitchen table. Does any of that count?</p>
<p><b>The space has to pass the IRS test before any math matters.</b></p>

<h2>And the two methods look like a math problem</h2>
<p>One method is a flat rate. The other wants your rent, utilities and insurance split by square footage. You don&rsquo;t know which gives the right answer, so you skip both.</p>

<h2>What guessing costs you</h2>
<ul>
<li><b>Mixed-use space fails.</b> IRS Topic 509 says that when the exclusive use rule applies, you can&rsquo;t deduct expenses for any part of your home used for both personal and business purposes. A guest room office generally doesn&rsquo;t qualify.</li>
<li><b>The deduction has a ceiling.</b> You can&rsquo;t deduct home office expenses beyond the gross income limit from the business use of your home. Under the regular method, some of the excess may carry forward to next year. Under the simplified method, there&rsquo;s no carryover.</li>
<li><b>Records you can&rsquo;t rebuild.</b> The regular method needs actual expenses and records. Recreating a year of utility bills in March is slow.</li>
</ul>

<h2>Picture this instead</h2>
<p>You have a one-page home office file: a floor sketch with square footage, a yes-or-no on each IRS test, both methods worked out, and the bills behind every number. <b>Your preparer gets a decision you can defend, not a shrug.</b></p>

<h2>Does your home office qualify?</h2>
<p>Per IRS Topic 509, the space generally must be used:</p>
<ol>
<li><b>Regularly and exclusively for business.</b> A room or a clearly separate area used only for work. No family use.</li>
<li><b>As your principal place of business.</b> Your home office can count if you use it for administrative or management work, like billing and bookkeeping, and you have no other fixed location where you do substantial amounts of that work.</li>
</ol>
<p>A separate structure that isn&rsquo;t attached to your home, like a studio, can also qualify. Two cases don&rsquo;t need exclusive use: regular storage of inventory or product samples when your home is the only fixed location of your business, and certain daycare use.</p>
<p>If you&rsquo;re an employee working from home, the IRS simplified-method page says employee home office use isn&rsquo;t deductible on your federal return. This guide is for the self-employed.</p>

<h2>Simplified vs regular: the home office deduction methods compared</h2>
<table>
<tr><th></th><th>Simplified method</th><th>Regular method (Form 8829)</th></tr>
<tr><td>How it&rsquo;s figured</td><td>$5 per square foot, up to 300 square feet</td><td>Business percentage of actual home costs</td></tr>
<tr><td>Depreciation</td><td>None (treated as zero)</td><td>On the business part of a home you own</td></tr>
<tr><td>Mortgage interest and property tax</td><td>Claimed in full on Schedule A if you itemize</td><td>Split between business and Schedule A</td></tr>
<tr><td>Excess over the income limit</td><td>No carryover</td><td>May carry forward</td></tr>
<tr><td>Records</td><td>Square footage and business use</td><td>Square footage plus every home expense</td></tr>
</table>
<p>The IRS says you can choose either method each year, by using it on a timely filed original return. Once you file, that year&rsquo;s choice is set.</p>

<h2>The measure-and-document method, with AI</h2>
<p>This works in ChatGPT, Claude, Gemini or Copilot. You don&rsquo;t need to be technical. Don&rsquo;t paste your address, account numbers or full bills. Our <a href="/ai-accounting/financial-data-safety-ai/">guide to keeping financial data safe with AI</a> lists what to strip.</p>
<ol>
<li><b>Measure.</b> Measure the office and the whole home. Length times width for each room.</li>
<li><b>Run the qualify prompt.</b> Prompt 1 asks you the IRS questions one at a time. Answer honestly.</li>
<li><b>Total your home costs.</b> Add up rent or mortgage interest, utilities, insurance and repairs for the year from your books. Our <a href="/ai-accounting/read-profit-and-loss-with-ai/">guide to reading your profit and loss with AI</a> helps you find them.</li>
<li><b>Run the compare prompt.</b> Prompt 2 works out both methods side by side.</li>
<li><b>Check the math and save the file</b> (next section).</li>
</ol>

<div class="callout"><b>Prompt 1: does my space qualify?</b><br>
Ask me yes-or-no questions, one at a time, to check whether my home office meets IRS rules for the self-employed: regular use, exclusive use, and principal place of business (including the administrative and management activities test). If I answer no to exclusive use, tell me whether the storage or daycare exceptions might apply, and what I&rsquo;d need to show. Don&rsquo;t decide for me. At the end, list each test with my answer.</div>

<div class="callout"><b>Prompt 2: compare the two methods.</b><br>
My office is [X] square feet. My home is [Y] square feet. My yearly home costs are: rent or mortgage interest [ ], utilities [ ], insurance [ ], repairs [ ]. Show (a) the simplified method at $5 per square foot, capped at 300 square feet, and (b) the regular method: business percentage = X &divide; Y, times each cost. Show every step as a formula I can check. Don&rsquo;t include depreciation. Remind me that both are limited by the gross income from my business.</div>

<div class="callout"><b>Example (made-up data).</b> A freelance bookkeeper rents a 1,500 sq ft apartment and uses a 150 sq ft room only for work.<br>
<b>Simplified:</b> 150 &times; $5 = $750.<br>
<b>Regular:</b> 150 &divide; 1,500 = 10%. Rent $24,000 + utilities $3,000 + renters insurance $300 = $27,300. 10% of $27,300 = $2,730.<br>
<b>What she checked:</b> she re-did both totals with a SUM formula, matched the rent to her lease and bank statements, and confirmed her business income was well above $2,730. She took the file to her preparer to decide.</div>

<h2>How to check the AI&rsquo;s home office math</h2>
<ol>
<li><b>Recompute the percentage yourself.</b> Office square feet divided by home square feet. One wrong digit changes everything.</li>
<li><b>Tie each cost to a record.</b> Every number needs a lease, bill or statement behind it.</li>
<li><b>Cap the simplified method.</b> 300 square feet at most, so $1,500 is the ceiling at $5 per foot.</li>
<li><b>Look for double counting.</b> If your phone or internet is already a business expense in your books, don&rsquo;t add it again as a home cost.</li>
</ol>
<p><b>AI does arithmetic and asks good questions. It can&rsquo;t see your room.</b> It doesn&rsquo;t replace your records or your responsibility for your return.</p>

<h2>What if you started working from home mid-year?</h2>
<p>The IRS simplified-method FAQ uses an average: for each month you count the business square footage (up to 300) only if you used it for business 15 or more days, then average over 12 months. Ask the AI to build that monthly table, then check each month yourself.</p>

<div class="callout"><b>State note.</b> States don&rsquo;t always follow federal rules. In California and other states, check your state tax agency&rsquo;s instructions before you claim a home office on a state return.</div>

<h2>Keep the file with your tax records</h2>
<p>Save the measurements, the AI&rsquo;s answers, your bills and a photo of the space. If you also drive from home to clients, our <a href="/ai-accounting/ai-mileage-logs/">AI mileage log guide</a> covers that record. For other costs people forget, see <a href="/ai-accounting/find-missed-deductions-with-ai/">how to find missed deductions with AI</a>. Rather have someone check it and file?</p>''',
 "Want your home office claimed from records, not guesses? At <a href=\"CTAURL\">Computatio</a>, we prepare returns from your records and check each deduction against them. Simple Return $350, Self-Employed Return $600.",
 [("IRS: Topic no. 509, Business use of home","https://www.irs.gov/taxtopics/tc509"),
  ("IRS: Simplified option for home office deduction","https://www.irs.gov/businesses/small-businesses-self-employed/simplified-option-for-home-office-deduction"),
  ("IRS: FAQs, simplified method for home office deduction","https://www.irs.gov/businesses/small-businesses-self-employed/faqs-simplified-method-for-home-office-deduction")],
 "home-office-deduction-ai"),
article("/ai-accounting/estimate-quarterly-taxes-with-ai/","/ai-accounting/","AI for Accounting",
 "Estimate quarterly taxes with AI, and check the math",
 "Estimate quarterly taxes with AI, and check the math",
 "Estimate quarterly taxes with AI: the 2026 IRS safe-harbor rules, due dates, a prompt that shows its work, and how to check every number.",
 "2026-12-02",
 "You&rsquo;re self-employed. No one withholds tax from your pay. Every quarter you guess what to send the IRS, and you&rsquo;re never sure it&rsquo;s right.",
 '''<div class="callout"><b>Quick answer.</b> To estimate quarterly taxes with AI, give it two numbers: last year&rsquo;s total tax and this year&rsquo;s projected profit. Ask it to figure the IRS &ldquo;required annual payment&rdquo;: the smaller of 90% of this year&rsquo;s tax or 100% of last year&rsquo;s tax (110% if last year&rsquo;s AGI was over $150,000, or $75,000 married filing separately). Divide by four. The last 2026 payment is due January 15, 2027. <b>Then check every step yourself.</b></div>

<h2>You&rsquo;re guessing what to pay each quarter</h2>
<p>Your income goes up and down. One month is great, the next is slow. Picking a number to send the IRS feels like a coin toss.</p>
<p><b>There&rsquo;s a rule for this, and it&rsquo;s simpler than it looks.</b></p>

<h2>And you don&rsquo;t trust the math, yours or the AI&rsquo;s</h2>
<p>You could ask a chatbot &ldquo;how much should I pay?&rdquo; But it doesn&rsquo;t know last year&rsquo;s return, and it may use the wrong year&rsquo;s rules. A confident wrong number is worse than no number.</p>

<h2>What getting it wrong costs</h2>
<ul>
<li><b>A penalty.</b> The IRS says individuals, including sole proprietors, generally must make estimated payments if they expect to owe $1,000 or more when they file. Pay too little, too late, and you may owe an underpayment penalty.</li>
<li><b>A big April bill.</b> Self-employment tax alone covers Social Security (12.4%) and Medicare (2.9%) on your net earnings. It adds up fast when nothing is withheld.</li>
<li><b>Cash you didn&rsquo;t need to send.</b> Overpaying ties up money your business could use until you get it back.</li>
</ul>

<h2>Picture this instead</h2>
<p>Four dates on your calendar. One number for each, figured from the IRS&rsquo;s own rule. A one-page worksheet that shows how you got there. <b>You pay, file the worksheet, and stop thinking about it until next quarter.</b></p>

<h2>How much should I pay in quarterly estimated taxes?</h2>
<p>Per the 2026 Form 1040-ES, you generally avoid the penalty if your payments (plus any withholding) cover the smaller of:</p>
<ol>
<li><b>90%</b> of the tax you&rsquo;ll show on your 2026 return, or</li>
<li><b>100%</b> of the tax shown on your 2025 return (it must cover all 12 months). Use <b>110%</b> if your 2025 AGI was more than $150,000 ($75,000 if married filing separately).</li>
</ol>
<p>The prior-year number is the easy one: it&rsquo;s already on last year&rsquo;s return. The current-year number needs an estimate, and that&rsquo;s where AI helps.</p>

<h2>2026 quarterly estimated tax due dates</h2>
<table>
<tr><th>Payment</th><th>Due date (2026 Form 1040-ES)</th></tr>
<tr><td>1st</td><td>April 15, 2026</td></tr>
<tr><td>2nd</td><td>June 15, 2026</td></tr>
<tr><td>3rd</td><td>September 15, 2026</td></tr>
<tr><td>4th</td><td>January 15, 2027</td></tr>
</table>
<p>You don&rsquo;t have to make the January payment if you file your 2026 return by February 1, 2027, and pay the full balance with it. If a due date falls on a weekend or legal holiday, the IRS treats a payment on the next business day as on time.</p>

<h2>The two-number method: estimate quarterly taxes with AI</h2>
<p>This works in ChatGPT, Claude, Gemini or Copilot. You don&rsquo;t need to be technical. Don&rsquo;t paste your Social Security number or your full return. Our <a href="/ai-accounting/financial-data-safety-ai/">guide to keeping financial data safe with AI</a> lists what to strip.</p>
<ol>
<li><b>Find last year&rsquo;s total tax and AGI</b> on your 2025 return.</li>
<li><b>Project this year&rsquo;s net profit.</b> Take your profit so far from your books and estimate the rest of the year. Our <a href="/ai-accounting/read-profit-and-loss-with-ai/">guide to reading your profit and loss with AI</a> helps.</li>
<li><b>Run the prompt below.</b> It works both safe-harbor numbers and picks the smaller.</li>
<li><b>Check every line</b> (next section).</li>
<li><b>Pay</b> through IRS Direct Pay or EFTPS (both free) or your IRS online account, and save the confirmation.</li>
</ol>

<div class="callout"><b>Prompt you can copy:</b><br>
Use the 2026 IRS Form 1040-ES rules. My 2025 total tax was [ ] and my 2025 AGI was [ ]. My filing status is [ ]. I expect 2026 net profit from self-employment of [ ], and other income of [ ]. (1) Figure 2026 self-employment tax: multiply net profit by 92.35%, then apply 12.4% Social Security (only up to the 2026 limit of $184,500) and 2.9% Medicare. (2) Using the 1040-ES worksheet, estimate my 2026 income tax and total tax, and take 90% of it. (3) Figure the prior-year amount: 100% of my 2025 tax, or 110% if my 2025 AGI was over $150,000 ($75,000 married filing separately). (4) Tell me the smaller of (2) and (3), and that amount divided by four. Show every formula. Flag any number you assumed.</div>

<div class="callout"><b>Example (made-up data).</b> A freelance web designer, filing single, runs the prompt.<br>
<b>Inputs:</b> 2025 total tax $9,600; 2025 AGI $72,000; 2026 projected net profit $60,000.<br>
<b>Self-employment tax:</b> $60,000 &times; 92.35% = $55,410. $55,410 &times; 15.3% (12.4% + 2.9%) = $8,477.73.<br>
<b>Income tax from the worksheet:</b> $4,900 (made-up figure). Total 2026 tax: $13,377.73. 90% of that: $12,039.96.<br>
<b>Prior year:</b> AGI is under $150,000, so 100% of $9,600 = $9,600.<br>
<b>Required annual payment:</b> the smaller, $9,600. Per quarter: $2,400.<br>
<b>What she checked:</b> she re-did each multiplication in a spreadsheet, confirmed $9,600 on her 2025 return, and noted the January 15, 2027 date for her last payment.</div>

<h2>How to check the AI&rsquo;s estimate</h2>
<ol>
<li><b>Confirm the inputs.</b> Last year&rsquo;s tax and AGI must come from your actual return, not from memory.</li>
<li><b>Re-do the self-employment math</b> in a spreadsheet: profit &times; 0.9235, then &times; 0.153 (Social Security only up to $184,500 for 2026).</li>
<li><b>Check the year.</b> If the AI cites a different year&rsquo;s wage limit or dates, rerun it.</li>
<li><b>Compare with your tax software or preparer</b> before you rely on the income tax estimate. That part is the hardest to get right.</li>
</ol>
<p><b>AI shows the work. You check it and you own the payment.</b> It doesn&rsquo;t replace accurate books or your responsibility for your return.</p>

<h2>What if my income is uneven?</h2>
<p>If most of your income comes late in the year, equal payments may not fit. The IRS says you may lower or avoid a penalty by annualizing your income and making unequal payments, using Form 2210 (Schedule AI) with your return. Ask your preparer before you use this method.</p>

<div class="callout"><b>State note.</b> States set their own rules. In California, the 2026 Form 540-ES instructions require estimates if you&rsquo;ll owe at least $500 ($250 if married filing separately), and the payments are uneven: 30% by April 15, 40% by June 15, nothing for September, and 30% by January 15, 2027. If your 2026 California AGI is $1,000,000 or more ($500,000 married filing separately), you can&rsquo;t use last year&rsquo;s tax as the base. Our <a href="/estimated-taxes/quarterly-estimated-taxes-california/">California quarterly estimated taxes guide</a> covers the details.</div>

<h2>Your next payment is January 15, 2027</h2>
<p>Run the prompt with your books through November, and you&rsquo;re ready. Our <a href="/estimated-taxes/q4-estimated-payment-january-15-2027/">Q4 payment checklist</a> walks through the last one. The estimate is only as good as your books. Want them kept current every month?</p>''',
 "Want an up-to-date profit number every month, so your quarterly estimate starts from real books? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: Estimated taxes","https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes"),
  ("IRS: 2026 Form 1040-ES","https://www.irs.gov/pub/irs-pdf/f1040es.pdf"),
  ("IRS: Topic no. 306, Penalty for underpayment of estimated tax","https://www.irs.gov/taxtopics/tc306"),
  ("California FTB: 2026 Instructions for Form 540-ES","https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.html")],
 "estimate-quarterly-taxes-with-ai"),
article("/ai-accounting/credit-card-reconciliation-ai/","/ai-accounting/","AI for Accounting",
 "AI credit card reconciliation: match statement to books",
 "AI credit card reconciliation: match statement to books",
 "AI credit card reconciliation, step by step: match your card statement to your books, fix refunds, payments and fees, and get the difference to zero.",
 "2026-12-03",
 "Your business card statement says one number. Your books say another. You&rsquo;ve scrolled both lists twice and still can&rsquo;t find the gap.",
 '''<div class="callout"><b>Quick answer.</b> To reconcile a credit card with AI, paste the statement lines as List A and your books&rsquo; card entries for the same dates as List B. Ask the AI to match them and explain every line that doesn&rsquo;t match. Fix each one in your books, then reconcile in your software until the difference is $0.00. <b>The statement is the truth. AI just finds the gaps faster.</b></div>

<h2>Your card balance doesn&rsquo;t match your books</h2>
<p>A bank account has deposits and checks. A credit card has charges, refunds, payments, interest and fees, and they all move the balance in different directions.</p>
<p><b>One refund recorded the wrong way can throw the whole month off.</b></p>

<h2>And the card is where personal charges sneak in</h2>
<p>You grabbed dinner on the business card. A charge posted two days after the statement closed. The payment from your checking account got booked as an expense. None of this shows up until you reconcile.</p>

<h2>What an unreconciled card costs you</h2>
<ul>
<li><b>Wrong expenses.</b> Booking a card payment as an expense counts the same costs twice: once as the charges, once as the payment.</li>
<li><b>Missing deductions.</b> A fee or interest charge that never made it into your books never reaches your return.</li>
<li><b>Weak records.</b> The IRS says you generally must keep records that support an item on your return until the period of limitations runs out, usually 3 years. A statement that never ties to your books is harder to stand behind.</li>
</ul>

<h2>Picture this instead</h2>
<p>Once a month you spend 20 minutes on the card. The AI lists what doesn&rsquo;t match. You fix three items. Your software shows a difference of $0.00. <b>You know your card balance is right, every month.</b></p>

<h2>The five card items AI should look for</h2>
<table>
<tr><th>Item</th><th>How it belongs in your books</th></tr>
<tr><td>Refunds and credits</td><td>Reduce the original expense. They lower the card balance.</td></tr>
<tr><td>Payments to the card</td><td>A transfer from your bank account, not an expense.</td></tr>
<tr><td>Interest and fees</td><td>Recorded as their own expense lines, from the statement.</td></tr>
<tr><td>Charges after the closing date</td><td>Belong on next month&rsquo;s statement. Leave them for next month&rsquo;s reconciliation.</td></tr>
<tr><td>Personal charges on a business card</td><td>Not a business expense. A sole proprietor usually records them as an owner draw.</td></tr>
</table>

<h2>The match-and-explain method for credit card reconciliation with AI</h2>
<p>This is the same method as our <a href="/ai-accounting/ai-bank-reconciliation/">AI bank reconciliation guide</a>, adjusted for a card. It works in ChatGPT, Claude, Gemini or Copilot. Remove the card number and anything you don&rsquo;t need first. Our <a href="/ai-accounting/financial-data-safety-ai/">guide to financial data safety with AI</a> lists what to strip.</p>
<ol>
<li><b>Get the statement.</b> Note the closing date, the beginning balance and the ending balance.</li>
<li><b>Export your books.</b> Pull every entry in your card account for the same period, through the closing date.</li>
<li><b>Run the prompt below.</b></li>
<li><b>Fix each item</b> in your books: add what&rsquo;s missing, recategorize what&rsquo;s wrong, and leave late charges for next month.</li>
<li><b>Reconcile in your software</b> (see below) and save the report.</li>
</ol>

<div class="callout"><b>Prompt you can copy:</b><br>
List A is my business credit card statement for [period], closing [date]. Beginning balance [ ], ending balance [ ]. List B is the entries in my books for this card for the same period. Match each line in A to a line in B by date and amount (allow 3 days for posting). Then list: (1) lines in A not in B, (2) lines in B not in A, (3) matched lines with different amounts. For each, say whether it looks like a refund, a payment to the card, interest or a fee, a charge after the closing date, or a possible personal charge, and what entry would fix it. Don&rsquo;t invent transactions. Show that beginning balance + charges + fees and interest &minus; payments &minus; refunds = ending balance.</div>

<div class="callout"><b>Example (made-up data).</b> A small agency reconciles its November card statement.<br>
<b>Statement (List A):</b> beginning balance $1,240.00; payment $1,240.00; design software $54.99; ads $300.00; office supplies $86.40; restaurant $62.00; refund from the supply store $25.00; late fee $29.00. Ending balance $507.39.<br>
<b>Books (List B):</b> software $54.99; ads $300.00; supplies $86.40; the $1,240.00 payment booked as an expense; a $40.00 charge dated December 1.<br>
<b>AI&rsquo;s findings:</b> refund, late fee and restaurant are missing from the books. The payment is booked as an expense but should be a transfer from checking. The $40.00 charge is after the closing date.<br>
<b>What the owner did:</b> recorded the refund against supplies and the late fee as a fee, recorded the dinner (personal) as an owner draw, fixed the payment as a transfer, and left the December charge for next month. She checked the math: $1,240.00 + $54.99 + $300.00 + $86.40 + $62.00 + $29.00 &minus; $1,240.00 &minus; $25.00 = $507.39.</div>

<h2>How to check your credit card reconciliation</h2>
<p>The AI&rsquo;s list is a starting point. The check is your software&rsquo;s reconcile screen. In QuickBooks Online, per Intuit&rsquo;s help page (updated August 2026):</p>
<ol>
<li>Open Reconcile and choose the credit card account.</li>
<li>Enter the ending balance and ending date from the statement.</li>
<li>Check off each transaction that matches the statement.</li>
<li>Keep going until the difference is $0.00, then finish.</li>
</ol>
<p>If the difference isn&rsquo;t zero, Intuit says to recheck the beginning balance, the ending balance and date, and look for errors or duplicates in transactions you entered by hand. Intuit advises against forcing it with an adjustment; talk to your accountant first. Other software has a similar screen. If you use QuickBooks, our guide to <a href="/ai-accounting/quickbooks-ai-banking-suggestions/">checking QuickBooks AI banking suggestions</a> helps catch miscategorized lines before you get here.</p>
<p><b>AI explains the gaps. The statement and your software confirm the fix.</b> Keep the statement, the receipts and the reconciliation report with your records.</p>

<h2>What if the card mixes business and personal charges?</h2>
<p>Run the prompt anyway, and record personal charges as owner draws. Better, keep a card that&rsquo;s only for business. Our <a href="/ai-accounting/separate-business-personal-expenses-ai/">guide to separating business and personal expenses with AI</a> shows how to sort what&rsquo;s already mixed.</p>

<h2>Make it a monthly habit</h2>
<p>Reconcile each card when the statement closes, not in April. Twenty minutes a month beats a weekend in spring. Rather have every card and account reconciled for you?</p>''',
 "Want every card and bank account reconciled each month without doing it yourself? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: Publication 583, Starting a business and keeping records","https://www.irs.gov/publications/p583"),
  ("IRS: How long should I keep records?","https://www.irs.gov/businesses/small-businesses-self-employed/how-long-should-i-keep-records"),
  ("Intuit: Reconcile an account in QuickBooks Online","https://quickbooks.intuit.com/learn-support/en-us/help-article/statement-reconciliation/reconcile-account-quickbooks-online/L3XzsllsK_US_en_US")],
 "credit-card-reconciliation-ai"),
article("/ai-accounting/ai-mileage-logs/","/ai-accounting/","AI for Accounting",
 "AI mileage logs: what to track and what the IRS expects",
 "AI mileage logs: what to track and what the IRS expects",
 "AI mileage logs that meet IRS rules: what to record for each trip, the two 2026 mileage rates, and prompts to turn your notes into a clean log.",
 "2026-12-04",
 "You drive to clients, the bank and the supply store. You know those miles are worth something at tax time. But your log is a few calendar entries and a guess.",
 '''<div class="callout"><b>Quick answer.</b> For each business trip, the IRS expects a record of the date, where you went, the business purpose and the miles, plus your total miles for the year, written at or near the time. AI can turn rough notes into a clean log and total it. It can&rsquo;t create miles you didn&rsquo;t record. For 2026, the IRS business rate is 72.5 cents per mile from January 1 to June 30 and 76 cents from July 1 to December 31.</div>

<h2>Your mileage log is a mess</h2>
<p>Some trips are in your calendar. Some are in your texts. Some are only in your memory. Come January, you&rsquo;re rebuilding a year from scraps.</p>
<p><b>Miles you can&rsquo;t show are miles you can&rsquo;t claim.</b></p>

<h2>And you&rsquo;re not sure which trips count</h2>
<p>Is the drive to your studio business? What about stopping at the bank on the way home? The rules feel fuzzy, so you either claim too much or skip it all.</p>

<h2>What a weak log costs you</h2>
<ul>
<li><b>Estimates don&rsquo;t count.</b> IRS Publication 463 (2025) says you can&rsquo;t deduct amounts you approximate or estimate.</li>
<li><b>Commuting isn&rsquo;t deductible.</b> Driving between your home and your main or regular place of work is personal commuting, no matter how far it is.</li>
<li><b>The wrong rate.</b> The 2026 business rate changed mid-year. A log without dates can&rsquo;t show which miles get which rate.</li>
</ul>

<h2>Picture this instead</h2>
<p>Every Friday you spend five minutes turning the week&rsquo;s notes into log rows. In January you have one table: every trip, a purpose for each, and totals split at June 30. <b>Your mileage number takes one formula, not one weekend.</b></p>

<h2>What does the IRS expect in a mileage log?</h2>
<p>Per Publication 463 (2025), the most recent edition we found, your car records should show:</p>
<ul>
<li>The <b>mileage for each business use</b> and your <b>total miles for the year</b>.</li>
<li>The <b>date</b> of each trip.</li>
<li>The <b>destination</b> (where you went for business).</li>
<li>The <b>business purpose</b>, in writing, unless it&rsquo;s clear from the circumstances.</li>
<li>The car&rsquo;s cost and the date you started using it for business.</li>
</ul>
<p>Record each trip at or near the time. The IRS says a log kept weekly that covers the week&rsquo;s use counts as timely, and a record prepared on a computer can be adequate. Publication 463 doesn&rsquo;t mention phone apps by name.</p>

<h2>2026 standard mileage rates for business</h2>
<table>
<tr><th>Period</th><th>Business rate (IRS)</th></tr>
<tr><td>January 1 to June 30, 2026</td><td>72.5 cents per mile</td></tr>
<tr><td>July 1 to December 31, 2026</td><td>76 cents per mile</td></tr>
<tr><td>2025, for comparison</td><td>70 cents per mile</td></tr>
</table>
<p>With the standard rate, you can still deduct business parking fees and tolls on top. A few rules to know: for a car you own, you generally must choose the standard rate in the first year you use it for business, and you can&rsquo;t use it if you run five or more cars for business at the same time.</p>

<h2>The Friday-log method: build your mileage log with AI</h2>
<p>This works in ChatGPT, Claude, Gemini or Copilot. You don&rsquo;t need to be technical. Leave out home addresses and client names you don&rsquo;t need; a short label works. Our <a href="/ai-accounting/financial-data-safety-ai/">guide to keeping financial data safe with AI</a> lists what to strip.</p>
<ol>
<li><b>Capture during the week.</b> Note each trip when it happens: date, where, why, and odometer start and end (or trip miles).</li>
<li><b>Every Friday, run Prompt 1.</b> It turns your notes into log rows and flags gaps.</li>
<li><b>Fill the gaps yourself</b> while you still remember. If you can&rsquo;t, leave the trip out.</li>
<li><b>Paste the rows into one spreadsheet</b> for the year.</li>
<li><b>At year-end, run Prompt 2</b> and check the totals (next section).</li>
</ol>

<div class="callout"><b>Prompt 1: weekly cleanup.</b><br>
Here are my driving notes for the week of [date]. Turn them into a table with these columns: Date, Destination, Business purpose, Odometer start, Odometer end, Miles. Don&rsquo;t guess missing details: if a trip has no purpose, no destination or no miles, write MISSING in that cell and list it at the end. Flag any trip that looks like a commute between my home and my regular place of work: [describe it]. Total the business miles.</div>

<div class="callout"><b>Prompt 2: year-end totals.</b><br>
Here is my 2026 mileage log. Total business miles for January 1 to June 30 and for July 1 to December 31 separately. Multiply the first by $0.725 and the second by $0.76, and add them. List any row with a MISSING cell or no business purpose so I can review it. Show each formula. Then list business parking and tolls separately.</div>

<div class="callout"><b>Example (made-up data).</b> A mobile dog groomer runs Prompt 2.<br>
<b>Business miles:</b> January to June, 4,000. July to December, 5,000.<br>
<b>Math:</b> 4,000 &times; $0.725 = $2,900. 5,000 &times; $0.76 = $3,800. Total: $6,700.<br>
<b>Flags:</b> three trips with no purpose. She found two in her booking app and added them. She dropped the third.<br>
<b>Also:</b> $120 of client-site parking, listed on its own line.</div>

<h2>How to check your AI mileage log</h2>
<ol>
<li><b>Check the odometer math.</b> End minus start should equal miles on every row. A spreadsheet formula catches typos.</li>
<li><b>Check the split.</b> Confirm the June 30 cutoff is right and each half uses its own rate.</li>
<li><b>Compare to total miles.</b> Business miles can&rsquo;t exceed your total miles for the year. Note your odometer on January 1 and December 31.</li>
<li><b>Spot-check purposes</b> against your calendar or invoices.</li>
</ol>
<p><b>AI organizes what you recorded. It can&rsquo;t replace the record.</b> Keep your log and receipts at least 3 years from when you file the return that claims the deduction, per Publication 463.</p>

<h2>What if I didn&rsquo;t keep a log this year?</h2>
<p>Don&rsquo;t let AI invent one. Publication 463 says you may keep adequate records for part of the year and use them for the whole year, if you can show that period is representative. Start a proper log now, and ask your preparer what your records can support.</p>

<div class="callout"><b>State note.</b> Most state returns start from federal figures, but some states adjust them. In California and elsewhere, check your state tax agency&rsquo;s instructions before you rely on federal numbers for a state return.</div>

<h2>Start your log this Friday</h2>
<p>Your mileage is one of several deductions that need a record behind them. See how to <a href="/ai-accounting/find-missed-deductions-with-ai/">find missed deductions with AI</a>, and if you work from home, our <a href="/deductions/home-office-deduction-ai/">home office deduction guide</a>. For gas and repair receipts, see <a href="/ai-accounting/ai-receipt-scanning/">AI receipt scanning</a>. Rather have it tracked for you?</p>''',
 "Want mileage, receipts and every account kept in order all year? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: Publication 463 (2025), Travel, gift, and car expenses","https://www.irs.gov/publications/p463"),
  ("IRS: Standard mileage rates","https://www.irs.gov/tax-professionals/standard-mileage-rates"),
  ("IRS: 2026 standard mileage rates (Notice 2026-10)","https://www.irs.gov/forms-pubs/the-standard-mileage-rates-and-maximum-automobile-fair-market-values-have-been-updated-for-2026")],
 "ai-mileage-logs"),
article("/ai-accounting/tax-appointment-prep-with-ai/","/ai-accounting/","AI for Accounting",
 "How to prepare for your tax appointment with AI",
 "How to prepare for your tax appointment with AI",
 "Prepare for your tax appointment with AI: a document checklist for 2026 returns, prompts to find gaps, and how to check your numbers before you go.",
 "2026-12-07",
 "Your tax appointment is on the calendar. Your forms are in three inboxes, a drawer and a payment app. You&rsquo;re not sure what to bring, or what you&rsquo;ve forgotten.",
 '''<div class="callout"><b>Quick answer.</b> To prepare for your tax appointment with AI, collect every income form (W-2s, 1099s, 1095-A), your business totals, receipts for deductions and your estimated tax payment records. Then ask AI to build a checklist from last year&rsquo;s return, compare it with what you have, and list what&rsquo;s missing and the questions to ask. AI organizes; it doesn&rsquo;t decide what goes on your return.</div>

<h2>You don&rsquo;t know what to bring to your tax appointment</h2>
<p>Every year it&rsquo;s the same scramble. You show up with a folder, and your preparer asks for a form you never opened. A second meeting gets booked.</p>
<p><b>Most delays start with one missing form, not with hard tax questions.</b></p>

<h2>And your business numbers aren&rsquo;t ready</h2>
<p>If you&rsquo;re self-employed, the forms are only half of it. Your preparer also needs your income and expenses by category. If those live in bank exports and memory, the appointment turns into a bookkeeping session.</p>

<h2>What showing up unprepared costs you</h2>
<ul>
<li><b>You own the result.</b> The IRS says taxpayers are ultimately responsible for everything on their return, even when someone else prepares it.</li>
<li><b>Income without a form still counts.</b> You must report income whether or not you get a Form 1099-K.</li>
<li><b>Missing records hurt later.</b> The IRS can generally look back 3 years after you file, and 6 years if you leave out income worth more than 25% of the gross income on your return.</li>
</ul>

<h2>Picture this instead</h2>
<p>The week before your appointment, you spend one evening with an AI chat and your files. You walk in with a single packet: every form checked off, business totals that match your books, and a short list of questions. <b>Your preparer spends the hour on your return, not on a hunt.</b></p>

<h2>Tax appointment checklist for 2026 returns</h2>
<p>These come from the IRS&rsquo;s own &ldquo;get ready&rdquo; guidance. Check what applies to you.</p>
<table>
<tr><th>Item</th><th>Who it&rsquo;s for</th></tr>
<tr><td>Form W-2</td><td>Anyone with a job, including owners on payroll</td></tr>
<tr><td>Form 1099-NEC</td><td>Freelancers paid $2,000 or more by one client (the threshold for payments made after 2025)</td></tr>
<tr><td>Form 1099-K</td><td>Sellers paid through apps or marketplaces: sent for 2026 if payments topped $20,000 across more than 200 transactions</td></tr>
<tr><td>Forms 1099-INT, 1099-MISC, 1099-G, 1099-DA</td><td>Interest, other income, unemployment or state refunds, digital asset sales</td></tr>
<tr><td>Form 1095-A</td><td>Anyone with Marketplace health coverage</td></tr>
<tr><td>IRS letters, including an IP PIN notice</td><td>Anyone who got mail from the IRS this year</td></tr>
<tr><td>Receipts and records for deductions and credits</td><td>Everyone who itemizes or runs a business</td></tr>
<tr><td>Dates and amounts of estimated tax payments</td><td>Anyone who paid quarterly</td></tr>
<tr><td>Last year&rsquo;s return</td><td>Everyone (it&rsquo;s the best map of what to expect)</td></tr>
</table>

<h2>When do I need everything by?</h2>
<ul>
<li><b>February 1, 2027:</b> employers and clients must send 2026 W-2s and 1099-NECs. January 31 falls on a Sunday, so the date moves.</li>
<li><b>January 15, 2027:</b> the last 2026 estimated tax payment is due. You can skip it if you file your 2026 return by February 1, 2027, and pay the full balance with it.</li>
<li><b>April 15, 2027:</b> file your 2026 Form 1040 and pay any tax due. With an automatic extension, the filing date becomes October 15, 2027, but the payment date doesn&rsquo;t move.</li>
</ul>

<h2>The packet method: prepare for your tax appointment with AI</h2>
<p>This works in ChatGPT, Claude, Gemini or Copilot. You don&rsquo;t need to be technical. Before you paste anything, remove Social Security numbers, account numbers and addresses. Our <a href="/ai-accounting/financial-data-safety-ai/">guide to keeping financial data safe with AI</a> shows what to strip.</p>
<ol>
<li><b>Build your expected list.</b> Open last year&rsquo;s return and run Prompt 1 on the list of forms and schedules it used.</li>
<li><b>Gather and tick off.</b> Download each form as it arrives. Note anything new this year: a new client, a new account, a move.</li>
<li><b>Summarize your business.</b> Export a full-year profit and loss report and run Prompt 2. Our guide to <a href="/ai-accounting/read-profit-and-loss-with-ai/">reading a profit and loss with AI</a> walks through the report.</li>
<li><b>Write your questions.</b> Run Prompt 3 to turn loose worries into a short list.</li>
<li><b>Assemble one packet:</b> forms, the checklist, the business summary, the questions.</li>
</ol>

<div class="callout"><b>Prompt 1: expected documents.</b><br>
Here is a list of the forms and schedules on my 2025 return, with no personal details: [paste]. Here is what changed in 2026: [new clients, accounts, moves, life events]. Build a checklist of the tax documents I should expect for 2026, with who sends each one. Mark anything new. Don&rsquo;t guess amounts. Don&rsquo;t give tax advice; just list documents and questions for my preparer.</div>

<div class="callout"><b>Prompt 2: business summary.</b><br>
Here is my 2026 profit and loss by category: [paste]. Here are the totals of the 1099s I received: [paste]. Make a one-page summary: total income, expenses by category, and net profit. Compare my income to the 1099 totals and list any client or platform where they don&rsquo;t match. Flag any category that looks unusually large or any expense with no category. Show your math.</div>

<div class="callout"><b>Prompt 3: questions for my preparer.</b><br>
Here are things I&rsquo;m unsure about this year: [paste notes]. Turn them into a numbered list of short, clear questions for my tax preparer. Group them by topic. Don&rsquo;t answer them.</div>

<div class="callout"><b>Example (made-up data).</b> A freelance designer runs Prompt 2.<br>
<b>Income in books:</b> $68,400. <b>1099-NEC totals:</b> $61,000 from three clients.<br>
<b>Flag:</b> $7,400 has no 1099. She checks: $3,400 came from two small clients paid under $2,000 each, and $4,000 came through a payment app. All of it is income and goes on her return.<br>
<b>Also flagged:</b> $1,150 of &ldquo;uncategorized&rdquo; expenses. She sorts them before the appointment.</div>

<h2>How to check the packet before you go</h2>
<ol>
<li><b>Tie the numbers to the source.</b> Every figure in the summary should match a form or your books. Recompute any total that AI did.</li>
<li><b>Check income both ways.</b> Forms should never exceed your books for the same client. If they do, find out why.</li>
<li><b>Match estimated payments</b> to your bank statement or your IRS online account.</li>
<li><b>Keep the receipts.</b> A good preparer asks to see records. AI&rsquo;s summary is not a record.</li>
</ol>
<p><b>At the appointment, review the finished return before you sign, and never sign a blank or incomplete one.</b> Make sure any refund goes to your own bank account.</p>

<div class="callout"><b>State note.</b> Most states have their own forms and dates. California, for example, has its own return and estimated payments. Ask your preparer which state documents to bring, and check your state tax agency&rsquo;s site.</div>

<h2>Walk in ready</h2>
<p>If your year-end books aren&rsquo;t done, start with our <a href="/bookkeeping/year-end-bookkeeping-checklist-ai/">year-end bookkeeping checklist</a>, then <a href="/ai-accounting/find-missed-deductions-with-ai/">find missed deductions with AI</a>. Rather hand the packet to someone who does the rest?</p>''',
 'Want your return prepared from organized records? At <a href="CTAURL">Computatio</a>, we prepare returns from your records and check each number against them. Simple Return $350, Self-Employed Return $600.',
 [("IRS: Get ready to file your taxes","https://www.irs.gov/individuals/get-ready-to-file-your-taxes"),
  ("IRS: Tips for choosing a tax professional","https://www.irs.gov/newsroom/tips-for-choosing-a-tax-professional"),
  ("IRS: Understanding your Form 1099-K","https://www.irs.gov/businesses/understanding-your-form-1099-k"),
  ("IRS: Publication 509 (2027), Tax Calendars","https://www.irs.gov/pub/irs-pdf/p509.pdf"),
  ("IRS: How long should I keep records?","https://www.irs.gov/businesses/small-businesses-self-employed/how-long-should-i-keep-records")],
 "tax-appointment-prep-with-ai"),
article("/estimated-taxes/q4-estimated-payment-january-15-2027/","/estimated-taxes/","Estimated taxes",
 "Q4 estimated tax payment due January 15, 2027: a checklist",
 "Q4 estimated tax payment due January 15, 2027: a checklist",
 "Q4 estimated tax payment for 2026 is due January 15, 2027. What to pay, how to catch up a missed payment, ways to pay, and a prompt to check your math.",
 "2026-12-08",
 "The year is almost over, and one estimated payment is left. You&rsquo;re not sure how much it should be, or whether you&rsquo;re already behind.",
 '''<div class="callout"><b>Quick answer.</b> The fourth 2026 estimated tax payment is due <b>January 15, 2027</b>. To size it, take your required annual payment (the smaller of 90% of your 2026 tax or 100% of your 2025 tax, 110% if your 2025 AGI was over $150,000), subtract what you&rsquo;ve paid for 2026 so far, and pay the rest. You can skip it if you file your 2026 return by February 1, 2027, and pay the full balance with it.</div>

<h2>You don&rsquo;t know what your Q4 estimated payment should be</h2>
<p>Your income moved around this year. A big client paid late, or a slow summer cut profit. The number you wrote down in April may not fit anymore.</p>
<p><b>The last payment is where the year&rsquo;s math has to come out right.</b></p>

<h2>And you might have missed one</h2>
<p>September got busy, and the third payment slipped. Now you wonder if the damage is done, or if January can fix it.</p>

<h2>What a wrong or missed payment costs</h2>
<ul>
<li><b>Who has to pay.</b> The IRS says you generally owe estimated tax if you expect to owe at least $1,000 for 2026 after withholding and refundable credits.</li>
<li><b>The penalty grows with time.</b> It depends on how much you underpaid, how long it stayed underpaid, and the IRS&rsquo;s quarterly interest rates.</li>
<li><b>A refund doesn&rsquo;t erase it.</b> The IRS says the penalty may apply even if it owes you a refund.</li>
</ul>

<h2>Picture this instead</h2>
<p>It&rsquo;s the second week of January. You know exactly what you&rsquo;ve paid for 2026, you know your target, and the difference is one number. You pay it online in five minutes and save the confirmation. <b>No guessing, and no surprise in April.</b></p>

<h2>How much should my Q4 estimated payment be?</h2>
<p>Use the 2026 Form 1040-ES rules. Your required annual payment is the smaller of:</p>
<ul>
<li><b>90%</b> of the tax you expect on your 2026 return, or</li>
<li><b>100%</b> of the tax on your 2025 return. Use <b>110%</b> if your 2025 AGI was over $150,000 ($75,000 if married filing separately).</li>
</ul>
<p>Then: <b>required annual payment &minus; 2026 estimated payments made &minus; 2026 withholding = your Q4 target.</b> Our guide to <a href="/ai-accounting/estimate-quarterly-taxes-with-ai/">estimating quarterly taxes with AI</a> walks through the full worksheet.</p>
<p>If most of your income came late in the year, the IRS lets you use the annualized income installment method (Form 2210, Schedule AI) to reduce or remove a penalty on earlier payments. Ask your preparer if that fits you.</p>

<h2>The Q4 checklist: 5 steps before January 15</h2>
<ol>
<li><b>Close your books through December.</b> Your profit drives the 90% test. Our <a href="/bookkeeping/year-end-bookkeeping-checklist-ai/">year-end bookkeeping checklist</a> gets you there.</li>
<li><b>List every 2026 payment made.</b> Date and amount for each, from your bank statements and payment confirmations.</li>
<li><b>Find your 2025 total tax and AGI</b> on last year&rsquo;s return.</li>
<li><b>Run the prompt below</b> and check each line by hand.</li>
<li><b>Pay and save proof.</b> Keep the confirmation with your tax records.</li>
</ol>

<div class="callout"><b>Prompt: check my Q4 estimated payment.</b><br>
Use the 2026 IRS Form 1040-ES rules. My 2025 total tax was [ ] and my 2025 AGI was [ ]. My filing status is [ ]. My estimated 2026 total tax is [ ]. Here are my 2026 estimated payments with dates: [ ]. My 2026 withholding is [ ]. (1) Figure 90% of my 2026 tax. (2) Figure 100% of my 2025 tax, or 110% if my 2025 AGI was over $150,000 ($75,000 married filing separately). (3) Take the smaller as my required annual payment. (4) Subtract payments and withholding to get my January 15, 2027 payment. (5) Tell me which quarterly payments were short compared with one-quarter of the required annual payment. Show every formula. Don&rsquo;t guess any number I didn&rsquo;t give you.</div>

<div class="callout"><b>Example (made-up data).</b> A freelance photographer, single, no withholding.<br>
<b>2025 total tax:</b> $12,000; 2025 AGI under $150,000. <b>Estimated 2026 tax:</b> $15,500. 90% of that is $13,950.<br>
<b>Required annual payment:</b> the smaller, $12,000, or $3,000 a quarter.<br>
<b>Paid:</b> $3,000 in April and $3,000 in June. September was missed.<br>
<b>Q4 payment:</b> $12,000 &minus; $6,000 = $6,000 by January 15, 2027.<br>
<b>Flag:</b> the September payment was $3,000 short, so a penalty may apply for the time it went unpaid. Paying in January stops the clock but doesn&rsquo;t undo it.</div>

<h2>How do I pay the Q4 estimated payment?</h2>
<p>The 2026 Form 1040-ES lists these ways to pay:</p>
<table>
<tr><th>Method</th><th>What to know</th></tr>
<tr><td>Your IRS online account</td><td>Online, no voucher</td></tr>
<tr><td>IRS Direct Pay</td><td>Online, no voucher</td></tr>
<tr><td>EFTPS (Electronic Federal Tax Payment System)</td><td>Online, no voucher</td></tr>
<tr><td>Debit card, credit card or digital wallet</td><td>Online; check any processing fee before you pay</td></tr>
<tr><td>Check or money order</td><td>Payable to &ldquo;United States Treasury,&rdquo; mailed with the 1040-ES voucher; write &ldquo;2026 Form 1040-ES&rdquo; on it. Don&rsquo;t mail cash.</td></tr>
</table>

<h2>How to check your Q4 numbers</h2>
<ol>
<li><b>Re-add your payments</b> against your bank statement. Every payment the prompt used should show up there.</li>
<li><b>Confirm the base.</b> Your 2025 total tax comes from your 2025 return, not from a memory.</li>
<li><b>Recompute the subtraction</b> yourself. One line of arithmetic is easy to check and costly to get wrong.</li>
<li><b>Sanity-check profit.</b> If your December books aren&rsquo;t closed, the 90% figure is a guess. The 100% (or 110%) figure doesn&rsquo;t depend on this year&rsquo;s profit, which makes it the easier target to hit.</li>
</ol>
<p><b>AI does the arithmetic. You own the inputs and the payment.</b></p>

<h2>What if I can&rsquo;t pay by January 15?</h2>
<p>If you file your 2026 return by February 1, 2027, and pay everything you owe with it, the IRS doesn&rsquo;t require the fourth payment. Farmers and fishermen have their own rule: pay all estimated tax by January 15, 2027, or file and pay by March 1, 2027. Otherwise, pay what you can by the 15th; the penalty depends on how much is late and for how long.</p>

<div class="callout"><b>State note.</b> California&rsquo;s 2026 schedule is uneven: 30% in April, 40% in June, nothing in September and the last 30% on January 15, 2027. California&rsquo;s threshold is $500 ($250 married or RDP filing separately). You can skip the January payment if you file your 2026 California return by January 31, 2027, and pay in full. FTB Web Pay takes payments online. More in our <a href="/estimated-taxes/quarterly-estimated-taxes-california/">California quarterly estimated taxes guide</a>.</div>

<h2>Make it your last scramble</h2>
<p>Once Q4 is paid, gather your forms with our guide to <a href="/ai-accounting/tax-appointment-prep-with-ai/">preparing for your tax appointment with AI</a>. Rather have the return done for you?</p>''',
 'Want your 2026 return prepared from your books, with every estimated payment accounted for? At <a href="CTAURL">Computatio</a>, we prepare returns from your records. Simple Return $350, Self-Employed Return $600.',
 [("IRS: 2026 Form 1040-ES, Estimated Tax for Individuals","https://www.irs.gov/pub/irs-pdf/f1040es.pdf"),
  ("IRS: Underpayment of estimated tax by individuals penalty","https://www.irs.gov/payments/underpayment-of-estimated-tax-by-individuals-penalty"),
  ("IRS: Publication 509 (2027), Tax Calendars","https://www.irs.gov/pub/irs-pdf/p509.pdf"),
  ("FTB: 2026 Instructions for Form 540-ES","https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.html")],
 "q4-estimated-payment-january-15-2027"),
article("/deductions/collect-w9-contractors-ai/","/deductions/","Deductions",
 "Collect W-9s from contractors with AI before January",
 "Collect W-9s from contractors with AI before January",
 "Collect W-9s from contractors before 1099 season: who needs one, what to check on each form, and AI prompts to find gaps in your vendor list.",
 "2026-12-09",
 "January is when you file 1099s. It&rsquo;s also when you find out you never got a tax ID from the designer you paid in March.",
 '''<div class="callout"><b>Quick answer.</b> Collect a Form W-9 from every contractor you paid $2,000 or more in 2026 for services in your business, before you file 1099-NECs in January. Each W-9 gives you their legal name, tax classification, address and taxpayer identification number (TIN). AI can scan your payment list, total each payee and flag who still needs a W-9. It shouldn&rsquo;t store or handle the TINs themselves.</div>

<h2>You don&rsquo;t have W-9s for everyone you paid</h2>
<p>You paid a web developer, a bookkeeper, a photographer and a few one-off helpers. Some sent invoices. Some sent nothing but a payment-app handle. <b>A 1099 needs a name and TIN you can&rsquo;t make up.</b></p>

<h2>And you&rsquo;re not sure who even needs one</h2>
<p>Some contractors are corporations. Some you paid by card. Some you paid twice, under two names. Sorting that out in late January, while waiting on replies, is how deadlines slip.</p>

<h2>What a missing W-9 costs you</h2>
<ul>
<li><b>A late 1099.</b> For 2026 payments, Pub 509 puts the date for 1099-NECs on February 1, 2027 (January 31 falls on a Sunday).</li>
<li><b>Backup withholding.</b> If a payee doesn&rsquo;t give you a TIN, you may have to withhold a flat 24% from what you pay them. If you don&rsquo;t withhold when required, the IRS says you may become liable for the amount you didn&rsquo;t collect.</li>
<li><b>Wrong-name problems.</b> A W-9 from an LLC owned by one person should list the owner&rsquo;s name on line 1 and the LLC on line 2. Mix those up, and the name and TIN won&rsquo;t match.</li>
</ul>

<h2>Picture this instead</h2>
<p>It&rsquo;s mid-December. You have one table of every 2026 payee, with totals, and a column that says &ldquo;W-9 on file.&rdquo; Three rows say no. You send three short requests today. <b>In January, your 1099s take an hour, not a week of chasing.</b></p>

<h2>Who needs a W-9 for 1099-NEC?</h2>
<p>Per the IRS instructions for Forms 1099-MISC and 1099-NEC (Rev. December 2026):</p>
<table>
<tr><th>Payee</th><th>1099-NEC needed?</th></tr>
<tr><td>Individual or single-member LLC paid $2,000+ for services in your business</td><td>Yes</td></tr>
<tr><td>C or S corporation (including an LLC taxed as one)</td><td>Generally no; attorneys are an exception</td></tr>
<tr><td>Anyone you paid by credit card or payment card</td><td>No; the card processor reports it on Form 1099-K</td></tr>
<tr><td>Personal payments, not for your business</td><td>No</td></tr>
</table>
<p><b>Ask for a W-9 from every new contractor anyway.</b> The form&rsquo;s tax classification box is how you learn whether they&rsquo;re a corporation. The $2,000 threshold is for payments made after 2025; see our <a href="/deductions/1099-nec-2000-threshold/">guide to the $2,000 1099-NEC threshold</a>.</p>

<h2>What&rsquo;s on a W-9, and what to check</h2>
<p>The current Form W-9 (Rev. March 2024) asks for:</p>
<ol>
<li><b>Line 1:</b> the legal name. For a one-owner LLC, the owner&rsquo;s name.</li>
<li><b>Line 2:</b> the business or LLC name, if different.</li>
<li><b>Line 3a:</b> one federal tax classification box.</li>
<li><b>Address</b> for mailing the 1099.</li>
<li><b>TIN:</b> a Social Security number or an EIN.</li>
<li><b>Signature and date</b> on the certification, under penalties of perjury.</li>
</ol>
<p>The form says to give it to the requester, not the IRS. You keep it. Requesters may also set up a system to collect W-9s electronically, as long as it meets the IRS conditions, including an electronic signature by the payee.</p>

<h2>The vendor sweep: find missing W-9s with AI</h2>
<p>This works in ChatGPT, Claude, Gemini or Copilot. You don&rsquo;t need to be technical. <b>Never paste TINs, Social Security numbers or W-9 images into an AI chat.</b> Use names, amounts and a yes/no column. Our <a href="/ai-accounting/financial-data-safety-ai/">guide to keeping financial data safe with AI</a> shows what to strip.</p>
<ol>
<li><b>Export 2026 payments</b> to vendors from your books or bank: date, payee, amount, payment method.</li>
<li><b>Add a column</b> &ldquo;W-9 on file&rdquo; (yes/no). Fill it from your folder.</li>
<li><b>Run Prompt 1</b> to total by payee and flag who needs a W-9.</li>
<li><b>Run Prompt 2</b> to draft a polite request.</li>
<li><b>Send requests through a safe channel,</b> such as a secure upload or e-signature tool, not plain email attachments.</li>
</ol>

<div class="callout"><b>Prompt 1: who still needs a W-9.</b><br>
Here are my 2026 business payments to vendors: date, payee, amount, payment method, W-9 on file (yes/no). (1) Merge payees that look like the same person or business and list the merges so I can confirm them. (2) Total payments per payee, leaving out payments made by credit card or debit card. (3) List every payee with a total of $2,000 or more and no W-9 on file. (4) List payees under $2,000 with no W-9 separately. Don&rsquo;t decide who is a corporation; mark that &ldquo;check W-9.&rdquo; Show the totals.</div>

<div class="callout"><b>Prompt 2: the request.</b><br>
Write a short, friendly email to a contractor asking for a completed and signed Form W-9 for my records, so I can file any required 1099 for 2026. Ask them to use [secure link] and not to email the form. Keep it under 90 words.</div>

<div class="callout"><b>Example (made-up data).</b> A small marketing agency runs Prompt 1 on 41 payments.<br>
<b>Merged:</b> &ldquo;J. Park Design&rdquo; and &ldquo;Jordan Park&rdquo; (owner confirmed they&rsquo;re the same).<br>
<b>Over $2,000, no W-9:</b> Jordan Park ($6,400), a video editor ($2,750), a copywriter ($2,100).<br>
<b>Left out:</b> $3,200 paid to a printer by business credit card.<br>
<b>Under $2,000, no W-9:</b> two payees. The owner requests those too, for next year.</div>

<h2>How to check the sweep</h2>
<ol>
<li><b>Re-add one payee</b> by hand from your bank or books. The AI total should match to the cent.</li>
<li><b>Confirm every merge.</b> Two names can be two people.</li>
<li><b>Check payment methods.</b> A transfer through a payment app is not always a card payment; check how you paid.</li>
<li><b>Read each W-9 when it arrives:</b> signed, one box in 3a, owner on line 1 for a one-owner LLC.</li>
</ol>
<p>The IRS also runs a TIN Matching program that lets payers who must file information returns check a name and TIN before filing. You reach it through the IRS website.</p>

<div class="callout"><b>State note.</b> California&rsquo;s EDD asks businesses to report independent contractors (individuals, sole proprietors and single-member LLCs) on Form DE 542 within 20 calendar days when you pay or contract for $600 or more and must file a 1099 for the work. That&rsquo;s another reason to collect the W-9 at the start of the job. Other states have their own rules; check your state agency.</div>

<h2>Send three requests today</h2>
<p>Once W-9s are in, you&rsquo;re ready for our guide to <a href="/deductions/send-1099-nec-by-january-31/">sending 1099-NECs to your contractors</a>. For the rest of year-end, see the <a href="/bookkeeping/year-end-bookkeeping-checklist-ai/">year-end bookkeeping checklist</a>. Rather have vendor records kept for you all year?</p>''',
 "Want vendor records, W-9s and every account kept in order all year? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: Form W-9 (Rev. March 2024)","https://www.irs.gov/pub/irs-pdf/fw9.pdf"),
  ("IRS: Instructions for the Requester of Form W-9","https://www.irs.gov/pub/irs-pdf/iw9.pdf"),
  ("IRS: Instructions for Forms 1099-MISC and 1099-NEC (Rev. December 2026)","https://www.irs.gov/pub/irs-pdf/i1099mec.pdf"),
  ("IRS: Topic no. 307, Backup withholding","https://www.irs.gov/taxtopics/tc307"),
  ("IRS: Publication 509 (2027), Tax Calendars","https://www.irs.gov/pub/irs-pdf/p509.pdf")],
 "collect-w9-contractors-ai"),
article("/ai-accounting/quickbooks-ai-bank-matching-reconcile/","/ai-accounting/","AI for Accounting",
 "QuickBooks AI bank matching: check it before you reconcile",
 "QuickBooks AI bank matching: check it before you reconcile",
 "QuickBooks AI bank matching suggests matches with confidence badges. How to review each one, undo a wrong match, and reconcile to $0.00.",
 "2026-12-10",
 "QuickBooks now suggests a match for almost every bank transaction. It&rsquo;s fast. But one wrong match can throw off a reconciliation you&rsquo;ll spend an hour untangling.",
 '''<div class="callout"><b>Quick answer.</b> As of December 10, 2026, QuickBooks Online&rsquo;s AI-powered bank transactions page suggests matches between downloaded bank transactions and records you already entered, with green (high) or blue (medium) confidence badges. It&rsquo;s available on all QuickBooks Online plans; the &ldquo;Ready to post&rdquo; group needs Essentials, Plus or Advanced. Nothing posts until you select it. <b>Check each match against the statement, then reconcile until the difference is $0.00.</b></div>

<h2>QuickBooks AI bank matching is fast, but is it right?</h2>
<p>You open Bank transactions and see &ldquo;Match&rdquo; already selected on row after row. Posting them all takes a minute. Checking them all feels like it defeats the point.</p>
<p><b>A match tells QuickBooks two records are the same money. If they aren&rsquo;t, your books are wrong in two places.</b></p>

<h2>And reconciling never comes out to zero</h2>
<p>At month-end, the reconcile screen shows a difference you can&rsquo;t explain. Somewhere in the last 80 posts is a match to the wrong invoice, or a duplicate.</p>

<h2>What a bad match costs you</h2>
<ul>
<li><b>Duplicates.</b> Add a bank line as new when the bill was already entered, and the expense counts twice.</li>
<li><b>Wrong open balances.</b> Match a payment to the wrong invoice, and one customer looks paid while another looks late.</li>
<li><b>Forced reconciliations.</b> QuickBooks lets you accept a difference, but it then creates an adjusting entry. Intuit&rsquo;s help page suggests talking to your accountant first and fixing the cause instead.</li>
<li><b>Intuit says so itself:</b> its November 2026 update notes that Intuit Intelligence can make mistakes.</li>
</ul>

<h2>Picture this instead</h2>
<p>Once a week you spend ten minutes in the Pending tab. Green matches get a quick look; blue ones get a real check. At month-end, the reconcile screen hits $0.00 on the first pass. <b>The AI does the sorting. You keep the say.</b></p>

<h2>What&rsquo;s new in QuickBooks bank matching</h2>
<p>Per Intuit&rsquo;s help pages (updated October and November 2026):</p>
<table>
<tr><th>Feature</th><th>What it does</th><th>Plans</th></tr>
<tr><td>AI match and category suggestions</td><td>Suggests a match to an existing record, or a category, in the Pending tab. Now includes partial and combined matches.</td><td>All QuickBooks Online plans</td></tr>
<tr><td>Match confidence badges</td><td>Green = high, blue = medium. Low-confidence matches are hidden; use &ldquo;Find match.&rdquo;</td><td>All</td></tr>
<tr><td>Review Signals</td><td>Green check, blue info, or orange alert, based on how much history backs the suggestion.</td><td>All</td></tr>
<tr><td>Missing match warnings</td><td>Warns when a matching invoice, bill or synced record may not exist yet, to avoid duplicates.</td><td>All</td></tr>
<tr><td>Ready to post</td><td>Groups your highest-confidence transactions so you can post them together.</td><td>Essentials, Plus, Advanced</td></tr>
</table>
<p>Intuit&rsquo;s November 2026 product update also says Intuit Intelligence will automatically match transactions and flag discrepancies between your books and bank. We couldn&rsquo;t find that discrepancy flag described on Intuit&rsquo;s help pages yet, so this guide doesn&rsquo;t rely on it.</p>

<h2>The match-then-tie method: review QuickBooks AI matches step by step</h2>
<p>You don&rsquo;t need to be technical. Have your bank statement PDF open next to QuickBooks.</p>
<ol>
<li><b>Go to All apps &gt; Accounting &gt; Bank transactions</b> and pick the account.</li>
<li><b>In the Pending tab, start with blue and orange.</b> For each suggested match, open it and compare <b>amount, date and payee</b> to the statement and to the invoice or bill it matches.</li>
<li><b>Check partial and combined matches closely.</b> The parts should add up exactly to the bank amount.</li>
<li><b>Heed missing match warnings.</b> If a bill or payroll record hasn&rsquo;t synced, wait or match it; don&rsquo;t add a second record.</li>
<li><b>Then the green ones.</b> Spot-check, and post. Use Ready to post only after you&rsquo;ve scanned the group.</li>
<li><b>Reconcile:</b> All apps &gt; Accounting &gt; Reconcile. Enter the statement&rsquo;s ending balance and date, check off only items on the statement, and work until the Difference is $0.00. Then Finish now.</li>
</ol>

<div class="callout"><b>Optional prompt for a second opinion.</b> Export the month&rsquo;s posted transactions and the statement lines (amounts, dates, short payee names only; no account numbers), and paste them into any AI chat:<br>
Here is List A (bank statement) and List B (posted QuickBooks transactions) for [account, month]. Match each line in A to one or more lines in B by amount and date (within 5 days). List: (1) A lines with no match, (2) B lines with no match, (3) any B line matched to more than one A line, (4) any combined match whose parts don&rsquo;t add up exactly. Don&rsquo;t guess; mark anything uncertain. Show your totals.</div>

<div class="callout"><b>Example (made-up data).</b> A two-person design studio reviews November.<br>
<b>Pending:</b> 62 transactions; 51 green, 9 blue, 2 orange.<br>
<b>Blue catch:</b> a $1,800 deposit matched to Invoice 1042, but the statement memo shows Invoice 1047 (also $1,800). Fixed before posting.<br>
<b>Missing match warning:</b> a $640 bill-pay withdrawal. The bill was in the bill-pay app but not synced yet. They waited a day and matched it.<br>
<b>Reconcile:</b> ending balance $14,382.17. Difference $0.00 on the first pass.</div>

<h2>How do I undo a wrong QuickBooks match?</h2>
<ol>
<li>Go to <b>Bank transactions</b>, pick the account, and open the <b>Posted</b> tab.</li>
<li>Find the transaction and open the link in the Added or Matched column to see what it matched.</li>
<li>Select <b>Undo</b>. The bank line goes back to Pending, unlinked, so you can match it correctly.</li>
</ol>
<p><b>If the transaction is already reconciled, stop.</b> Intuit says to talk to your accountant before changing it, because it can have a big impact on your accounts.</p>

<h2>How to check the result</h2>
<ol>
<li><b>Difference is $0.00</b> without accepting an adjustment.</li>
<li><b>Open invoices and bills look right.</b> Run your open invoices report; a customer who paid shouldn&rsquo;t still show a balance.</li>
<li><b>No duplicates.</b> Sort expenses by amount for the month and look for pairs.</li>
<li><b>Keep the statement</b> with your records. A match in software isn&rsquo;t a substitute for the source document.</li>
</ol>

<div class="callout"><b>State note.</b> Reconciling works the same in every state. If you collect sales tax, a wrong match on a sales deposit can also throw off what you report to your state, so fix it before you file.</div>

<h2>Keep the speed, keep the control</h2>
<p>For the method behind this, see our <a href="/ai-accounting/ai-bank-reconciliation/">AI bank reconciliation guide</a> and the <a href="/ai-accounting/credit-card-reconciliation-ai/">credit card version</a>. For QuickBooks&rsquo; report commentary, see <a href="/ai-accounting/quickbooks-report-insights-reconciliation-ai/">QuickBooks report insights</a>. Rather have someone review every match for you?</p>''',
 "Want every match reviewed and every account reconciled each month? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("Intuit: How AI suggestions help match and categorize bank transactions","https://quickbooks.intuit.com/learn-support/en-us/help-article/bank-transactions/ai-suggestions-help-match-categorize-bank/L8FHOh4AD_US_en_US"),
  ("Intuit: Learn about updates to the new AI-powered banking page","https://quickbooks.intuit.com/learn-support/en-us/help-article/matching-rules/learn-updates-new-ai-powered-banking-page/L0hR7A9Zf_US_en_US"),
  ("Intuit: Unmatch or move downloaded bank transactions","https://quickbooks.intuit.com/learn-support/en-us/help-article/bank-registers/unmatch-downloaded-bank-transactions-move-another/L71oaBb86_US_en_US"),
  ("Intuit: Reconcile an account in QuickBooks Online","https://quickbooks.intuit.com/learn-support/en-us/help-article/statement-reconciliation/reconcile-account-quickbooks-online/L3XzsllsK_US_en_US"),
  ("Intuit: What's new in QuickBooks Online, November 2026","https://quickbooks.intuit.com/r/product-update/whats-new-quickbooks-online-november-2026/")],
 "quickbooks-ai-bank-matching-reconcile"),
article("/ai-accounting/ai-for-contractors-job-costing/","/ai-accounting/","AI for Accounting",
 "AI for contractors: job costing and materials tracking",
 "AI for contractors: job costing and materials tracking",
 "AI for contractors: tag every material, labor and sub cost to a job, compare each job to its bid, and check the numbers against your receipts.",
 "2026-12-11",
 "You finished the kitchen remodel and got paid. But did you make money on it? The lumber yard receipts are in the truck, and half the card charges just say &ldquo;Home Depot.&rdquo;",
 '''<div class="callout"><b>Quick answer.</b> Job costing means tagging every cost (materials, subcontractors, labor, permits, equipment) to the job it belongs to, then comparing each job&rsquo;s total to what you bid. AI speeds up the tagging: give it your transactions and a job list, and it suggests a job for each line and flags the ones it can&rsquo;t place. You confirm each one against the receipt, then check that job totals add back to your books.</div>

<h2>You don&rsquo;t know which jobs make money</h2>
<p>Your bank balance tells you if the month was good. It doesn&rsquo;t tell you that the deck job lost money while the bathroom carried you. So you keep bidding the losers the same way.</p>
<p><b>Profit per job is the number that changes your next bid.</b></p>

<h2>And materials go missing on paper</h2>
<p>One supply run covers three jobs. Leftover tile goes into the next job. A return shows up as a credit two weeks later. By month-end, nobody can say which job used what.</p>

<h2>What untracked job costs cost you</h2>
<ul>
<li><b>Underpriced bids.</b> Without actuals, you bid from memory.</li>
<li><b>Weak records.</b> The IRS says supporting documents for business expenses include canceled checks, account statements, credit card slips and invoices, and sometimes it takes more than one to support a single expense.</li>
<li><b>1099 surprises.</b> For payments made after 2025, you generally file Form 1099-NEC for each subcontractor you paid $2,000 or more. Parts or materials count in that amount when they&rsquo;re incidental to the service.</li>
</ul>

<h2>Picture this instead</h2>
<p>Every Friday, you spend fifteen minutes with your week&rsquo;s transactions and an AI chat. Every line gets a job code. When a job closes, you see bid, actual and margin on one row. <b>Your next bid starts from real numbers.</b></p>

<h2>Set up job costing for contractors in 3 pieces</h2>
<ol>
<li><b>A job list.</b> One short code per job (for example J-104 Ortiz bath) plus &ldquo;Shop&rdquo; for overhead like tools, insurance and the truck.</li>
<li><b>Cost types.</b> Materials, Subcontractors, Labor, Permits and fees, Equipment rental. Keep it to five or six.</li>
<li><b>A rule for receipts.</b> Write the job code on the receipt or in the photo name the day you buy. Our <a href="/ai-accounting/ai-receipt-scanning/">AI receipt scanning guide</a> shows how to capture them.</li>
</ol>
<p>Keep business purchases on a business account or card. The IRS recommends a separate business account used only for business, and it makes tagging far easier. See <a href="/ai-accounting/separate-business-personal-expenses-ai/">separating business and personal expenses with AI</a>.</p>

<h2>The Friday tag-up: job costing with AI</h2>
<p>This works in ChatGPT, Claude, Gemini or Copilot. You don&rsquo;t need to be technical. Use client labels, not names and addresses; see our <a href="/ai-accounting/financial-data-safety-ai/">data safety guide</a>.</p>

<div class="callout"><b>Prompt 1: tag the week.</b><br>
Here is my job list: [codes and one-line descriptions, plus &ldquo;Shop&rdquo; for overhead]. Here are my cost types: Materials, Subcontractors, Labor, Permits and fees, Equipment rental. Here are this week&rsquo;s business transactions: date, payee, amount, memo, and any job code I wrote on the receipt. Give each line a job code and a cost type. If a receipt code exists, use it. If a line could belong to more than one job, or I gave no code and the memo doesn&rsquo;t say, mark it UNSURE and say why. Don&rsquo;t guess. List returns and credits separately with the job they should reduce.</div>

<div class="callout"><b>Prompt 2: job report.</b><br>
Here are all tagged costs for job [code] and the bid: [bid amount, by cost type if you have it]. Total actual costs by cost type. Compare each to the bid in dollars and percent. Then show bid price minus total cost as gross margin. List the three largest overruns. Show every formula.</div>

<div class="callout"><b>Example (made-up data).</b> A two-person remodeling crew closes job J-104, a bathroom.<br>
<b>Bid price:</b> $18,500. <b>Bid costs:</b> materials $5,200, tile sub $3,000, permits $450.<br>
<b>Actual:</b> materials $6,180 (one $410 supply run was split across J-104 and J-106 after checking the receipt), tile sub $3,000, permits $450, dumpster rental $395.<br>
<b>Total cost:</b> $10,025. <b>Gross margin before the crew&rsquo;s own labor:</b> $18,500 &minus; $10,025 = $8,475.<br>
<b>Flag:</b> materials ran $980 over bid, mostly tile waste. Next bath bid adds a waste allowance.</div>

<h2>How to check your job costs</h2>
<ol>
<li><b>Tie out to the books.</b> All job totals plus Shop should equal total expenses for the period. If not, something is untagged or double-tagged.</li>
<li><b>Check every UNSURE line</b> against the receipt or invoice. Split mixed receipts by line item.</li>
<li><b>Apply returns</b> to the job that bought the item.</li>
<li><b>Spot-check one job by hand</b> each month. The AI&rsquo;s total should match to the cent.</li>
<li><b>Track subcontractor totals for the year.</b> Anyone over $2,000 for services needs a 1099-NEC, so collect W-9s early. See <a href="/deductions/collect-w9-contractors-ai/">collecting W-9s with AI</a>.</li>
</ol>
<p><b>AI suggests the tags. Your receipts decide them.</b> Keep the receipts and invoices behind each job until the period of limitations for that return runs out, generally 3 years, per IRS Publication 583.</p>

<h2>What AI can&rsquo;t do for job costing</h2>
<p>It can&rsquo;t see which job a can of paint went into. It doesn&rsquo;t know your labor hours unless you give them. And it doesn&rsquo;t decide how to treat leftover stock on your tax return; ask your preparer about that.</p>

<div class="callout"><b>State note.</b> Sales tax on construction materials, and contractor licensing rules, vary by state. California, for example, has its own rules for contractors. Check your state tax agency and licensing board before you change how you price materials.</div>

<h2>Start with your next job</h2>
<p>Pick one open job, give it a code, and tag this week&rsquo;s costs. Then see the bigger picture with our guide to <a href="/ai-accounting/read-profit-and-loss-with-ai/">reading your profit and loss with AI</a>. Rather have it tracked for you every month?</p>''',
 "Want every job cost tagged and every account reconciled each month? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: What kind of records should I keep","https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep"),
  ("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583"),
  ("IRS: Instructions for Forms 1099-MISC and 1099-NEC (Rev. December 2026)","https://www.irs.gov/pub/irs-pdf/i1099mec.pdf")],
 "ai-for-contractors-job-costing"),
article("/ai-accounting/ai-for-real-estate-agents/","/ai-accounting/","AI for Accounting",
 "AI for real estate agents: commissions and expenses",
 "AI for real estate agents: commissions and expenses",
 "AI for real estate agents: track gross commission, splits and fees per deal, sort expenses for Schedule C, and match your totals to your 1099s.",
 "2026-12-14",
 "Your commission check never matches the number on the contract. Splits, desk fees, transaction fees and referral fees come out first, and you&rsquo;re left guessing what you actually earned.",
 '''<div class="callout"><b>Quick answer.</b> Real estate agents can use AI to turn closing statements and brokerage settlement sheets into a deal log: gross commission, your split, every fee, and net paid to you. Add your expenses by category, and AI can total income and costs for the year. Then check the gross figure against the Form 1099-NEC your brokerage sends; the IRS says line 1 of Schedule C should include the amounts on your 1099-NECs.</div>

<h2>You don&rsquo;t know what each deal really paid</h2>
<p>A $12,000 commission on paper becomes a $7,900 deposit. Somewhere between the two are a split, a franchise fee, a transaction fee and an E&amp;O charge. <b>If you only track deposits, your income number is wrong.</b></p>

<h2>And your expenses are everywhere</h2>
<p>Mileage to showings, staging, signs, MLS dues, your license renewal, portal ads, client gifts. Some on a card, some deducted from a check, some paid in cash at an open house.</p>

<h2>What sloppy commission records cost you</h2>
<ul>
<li><b>A mismatch with your 1099.</b> If your brokerage reports your commission before fees on Form 1099-NEC, and your Schedule C shows only net deposits, the two won&rsquo;t match. The IRS asks for a statement explaining any difference when 1099-NEC totals are higher than line 1.</li>
<li><b>Missed deductions.</b> Fees the brokerage withheld are real business costs, but only if you record them.</li>
<li><b>Self-employment status.</b> The IRS treats licensed real estate agents as self-employed for federal tax purposes when substantially all their pay is tied to sales, not hours, and a written contract says they won&rsquo;t be treated as employees. That means no withholding: you plan for tax yourself.</li>
</ul>

<h2>Picture this instead</h2>
<p>Every closing, you drop the settlement sheet into a chat and get one clean row: deal, gross, split, fees, net. In January, your gross matches your 1099s, your fees sit in their own category, and your mileage log is done. <b>Tax prep takes an afternoon.</b></p>

<h2>The deal log: commission tracking for real estate agents with AI</h2>
<p>This works in ChatGPT, Claude, Gemini or Copilot. You don&rsquo;t need to be technical. Strip client names and property addresses first; a deal number is enough. Our <a href="/ai-accounting/financial-data-safety-ai/">data safety guide</a> shows what to remove.</p>
<ol>
<li><b>Gather</b> each closing&rsquo;s brokerage settlement or commission statement.</li>
<li><b>Run Prompt 1</b> on each one, and paste the row into a yearly sheet.</li>
<li><b>Each month,</b> run Prompt 2 on your business card and bank transactions.</li>
<li><b>In January,</b> compare your gross total to each 1099-NEC you receive.</li>
</ol>

<div class="callout"><b>Prompt 1: one row per deal.</b><br>
Here is a commission statement from my brokerage, with names and addresses removed: [paste text]. Make one table row with: Deal ID, Closing date, Side (buyer/listing), Gross commission to me before any split, Brokerage split, Each fee withheld (name and amount), Referral fee paid, Net paid to me. Check that gross minus split minus fees minus referral equals net. If it doesn&rsquo;t, say so and show the gap. Don&rsquo;t guess missing amounts.</div>

<div class="callout"><b>Prompt 2: sort the month&rsquo;s expenses.</b><br>
Sort these business transactions into: Advertising and marketing, Car and truck, Licenses and dues, MLS and association fees, Office and software, Supplies, Client gifts, Brokerage fees, Other. Mark anything that could be personal as REVIEW. Total each category. Show your work.</div>

<div class="callout"><b>Example (made-up data).</b> A solo buyer&rsquo;s agent runs Prompt 1 on one closing.<br>
<b>Gross commission:</b> $12,000. <b>Brokerage split (30%):</b> $3,600. <b>Transaction fee:</b> $395. <b>E&amp;O fee:</b> $105.<br>
<b>Net:</b> $12,000 &minus; $3,600 &minus; $395 &minus; $105 = $7,900, which matches the deposit.<br>
<b>Bookkeeping:</b> $12,000 goes to income. The $3,600 split and $500 in fees go to their own expense lines (ask your preparer how to present the split).</div>

<h2>Which real estate agent expenses go where?</h2>
<table>
<tr><th>Expense</th><th>Note (2026 Schedule C instructions)</th></tr>
<tr><td>Driving to showings and closings</td><td>Standard mileage rate or actual costs. 2026 rate: 72.5 cents per mile January 1 to June 30, 76 cents July 1 to December 31.</td></tr>
<tr><td>License renewal and regulatory fees</td><td>Business licenses and regulatory fees paid each year to state or local governments go on the taxes and licenses line.</td></tr>
<tr><td>Signs, ads, portal leads</td><td>Advertising.</td></tr>
<tr><td>Fees your brokerage withheld</td><td>Record them as expenses so gross income can match your 1099.</td></tr>
</table>
<p>For the full mileage method, see our <a href="/ai-accounting/ai-mileage-logs/">AI mileage log guide</a>. Rules for client gifts and meals are narrower; see the <a href="/deductions/business-meal-deduction-ai/">business meal guide</a>.</p>

<h2>How to check your numbers</h2>
<ol>
<li><b>Every deal row balances:</b> gross minus split, fees and referrals equals the deposit in your bank.</li>
<li><b>Gross ties to your 1099s.</b> Add your gross by brokerage. If a 1099-NEC is higher than your total, find the deal you missed or write down why.</li>
<li><b>Fees aren&rsquo;t counted twice.</b> A fee withheld from a check shouldn&rsquo;t also appear as a card charge.</li>
<li><b>Keep the statements.</b> The settlement sheet is your source document; the AI table is a summary.</li>
</ol>
<p><b>AI does the arithmetic and sorting. The statements are the proof.</b></p>

<div class="callout"><b>State note.</b> States license agents and may tax income differently. California, for example, has its own income tax and estimated payments. Check your state tax agency, and see our <a href="/estimated-taxes/quarterly-estimated-taxes-california/">California estimated tax guide</a>.</div>

<h2>Log your next closing</h2>
<p>Start with your most recent deal and build the row. Then plan the tax side with <a href="/ai-accounting/estimate-quarterly-taxes-with-ai/">estimating quarterly taxes with AI</a>. Rather have your books kept for you?</p>''',
 "Want every commission, split and fee recorded and every account reconciled each month? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: Licensed real estate agents, real estate tax tips","https://www.irs.gov/businesses/small-businesses-self-employed/licensed-real-estate-agents-real-estate-tax-tips"),
  ("IRS: Statutory nonemployees","https://www.irs.gov/businesses/small-businesses-self-employed/statutory-nonemployees"),
  ("IRS: Instructions for Schedule C (2026)","https://www.irs.gov/instructions/i1040sc"),
  ("IRS: Standard mileage rates","https://www.irs.gov/tax-professionals/standard-mileage-rates")],
 "ai-for-real-estate-agents"),
article("/ai-accounting/excel-formula-errors-copilot-fix/","/ai-accounting/","AI for Accounting",
 "Excel formula errors in your books: fix them with Copilot",
 "Excel formula errors in your books: fix them with Copilot",
 "Excel formula errors like #REF!, #N/A and text-stored amounts in your bookkeeping sheet: fix them with error cards and Copilot, then check totals.",
 "2026-12-15",
 "Your expense sheet worked last month. Today a category total shows #REF!, a lookup says #N/A, and you&rsquo;re not sure the grand total is right either.",
 '''<div class="callout"><b>Quick answer.</b> As of December 15, 2026, Excel for Windows is rolling out descriptive error cards (Version 2611, Build 16.0.20625.20000 or later); Excel for the web already had them. Hover over a cell&rsquo;s error indicator to see what went wrong and how to fix it, with Show Calculation Steps. For supported errors, &ldquo;Fix this error&rdquo; asks Copilot to repair the formula, which needs a Copilot-eligible Microsoft 365 plan. <b>After any fix, check that your category totals still add up to your bank total.</b></div>

<h2>Excel formula errors break your bookkeeping sheet</h2>
<p>You deleted an empty column, and now a SUM shows #REF!. You pasted a bank export, and a lookup returns #N/A for half the rows. The sheet you trusted has holes.</p>
<p><b>An error you can see is the easy kind. The dangerous one is a total that&rsquo;s quietly wrong.</b></p>

<h2>And the error messages don&rsquo;t say much</h2>
<p>&ldquo;#VALUE!&rdquo; tells you something is wrong, not what. So you rewrite formulas by trial and error, and hope.</p>

<h2>What broken formulas cost you</h2>
<ul>
<li><b>Wrong numbers on your return.</b> A category total that skipped rows flows into your profit, your estimated tax and your Schedule C.</li>
<li><b>Hidden problems.</b> Microsoft notes that numbers stored as text can cause unexpected results, and that wrapping a lookup in IFERROR hides every error, not just the one you meant to catch.</li>
<li><b>Lost time.</b> An hour hunting one broken reference is an hour not spent on the business.</li>
</ul>

<h2>Picture this instead</h2>
<p>You hover over the error, read a plain explanation, step through the calculation, and fix it. Then you run a one-line check: categories add up to the bank total. <b>Two minutes, and you know the sheet is right.</b></p>

<h2>What&rsquo;s new: Excel formula error cards and Copilot</h2>
<table>
<tr><th>Part</th><th>What it does</th><th>Who gets it</th></tr>
<tr><td>Descriptive error card</td><td>Explains the error and likely causes when you hover over the error indicator</td><td>Excel for Windows Version 2611 or later (rolling out); Excel for the web</td></tr>
<tr><td>Show Calculation Steps</td><td>Walks through how the formula evaluates</td><td>Same</td></tr>
<tr><td>Fix this error</td><td>Asks Copilot to diagnose and repair a supported formula error</td><td>Needs Copilot in Excel: Microsoft 365 Personal or Family with an AI credits plan, Microsoft 365 Premium, or an eligible business plan</td></tr>
</table>
<p>Microsoft&rsquo;s post doesn&rsquo;t list which errors &ldquo;Fix this error&rdquo; supports, and Copilot editing needs Calculation Options set to Automatic.</p>

<h2>Fix the 3 most common bookkeeping sheet errors</h2>
<p>Make a copy of the workbook first, so you can compare before and after.</p>

<h3>1. Amounts stored as text</h3>
<p>A pasted bank export can bring amounts in as text. Excel usually marks them with a green triangle. Select the cells, click the error indicator, and choose <b>Convert to Number</b>. Or use =VALUE() in a helper column and paste the values back.</p>

<h3>2. #REF! after deleting a column</h3>
<p>A formula like =SUM(B2,C2,D2) turns into =SUM(B2,#REF!,C2) if you delete column C. Undo (Ctrl+Z) if you just did it. Otherwise rewrite it as a range, =SUM(B2:D2), which adjusts when columns inside it are deleted.</p>

<h3>3. #N/A in a category lookup</h3>
<p>The lookup can&rsquo;t find the value. In bookkeeping sheets the usual causes are an extra space (&ldquo;Software &rdquo;), a number stored as text, or approximate match turned on. Use TRIM, match the data types, and set exact match (FALSE in VLOOKUP).</p>

<div class="callout"><b>Prompt for Copilot or any AI chat.</b><br>
This formula in my bookkeeping sheet returns [error]: [paste formula]. The columns are: [describe]. Explain in plain words what&rsquo;s wrong. Suggest a fixed formula, and tell me exactly what it will change about the result. Don&rsquo;t wrap it in IFERROR unless I ask. Then give me one check I can run to confirm the totals are right.</div>

<div class="callout"><b>Example (made-up data).</b> A freelance photographer&rsquo;s 2026 expense sheet has 412 rows.<br>
<b>Error 1:</b> 37 card-export amounts stored as text. After Convert to Number, the Equipment total moves from $8,940 to $11,215.<br>
<b>Error 2:</b> the yearly total shows #REF! after a blank column was deleted. Rewritten as a range.<br>
<b>Error 3:</b> 12 rows show #N/A in the category lookup. The category list had &ldquo;Software &rdquo; with a trailing space. TRIM fixed it.<br>
<b>Check:</b> categories now total $48,302.55, the same as the bank and card downloads for the year.</div>

<h2>How to check a fix before you trust it</h2>
<ol>
<li><b>Tie to the source.</b> Sum of all categories equals the total of your bank and card exports for the same dates.</li>
<li><b>Count rows.</b> Rows in the sheet equal rows in the export. Nothing dropped.</li>
<li><b>Hand-check one category.</b> Filter it and add it on a calculator.</li>
<li><b>Read the new formula.</b> If Copilot&rsquo;s fix changes what the formula means (a different range, an added IFERROR), don&rsquo;t accept it until you understand why.</li>
</ol>
<p><b>Copilot fixes formulas. Your bank statement decides whether the number is right.</b></p>

<div class="callout"><b>State note.</b> Spreadsheet fixes work the same everywhere. But if your sheet feeds a state return or state estimated payments (California has its own), recheck those figures after any fix.</div>

<h2>Fix one error today</h2>
<p>Open your sheet, find one error, and run the check. For a cleaner start next time, see <a href="/ai-accounting/excel-copilot-clean-data-bank-exports/">cleaning bank exports with Excel Copilot</a> and <a href="/ai-accounting/ai-excel-google-sheets-bookkeeping/">AI for Excel and Google Sheets bookkeeping</a>. More pitfalls in <a href="/ai-accounting/ai-bookkeeping-mistakes/">common AI bookkeeping mistakes</a>. Rather have the books kept for you?</p>''',
 "Want your books kept in proper software and reconciled every month instead of a fragile spreadsheet? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("Microsoft: What's New in Excel (November 2026)","https://techcommunity.microsoft.com/blog/excelblog/whats-new-in-excel-november-2026/4573867"),
  ("Microsoft: Frequently asked questions about Copilot in Excel","https://support.microsoft.com/en-us/excel/copilot/frequently-asked-questions-about-copilot-in-excel"),
  ("Microsoft: Convert numbers stored as text to numbers","https://support.microsoft.com/en-us/excel/convert-numbers-stored-as-text-to-numbers-in-excel"),
  ("Microsoft: How to correct a #REF! error","https://support.microsoft.com/en-US/Excel/how-to-correct-a-ref-error"),
  ("Microsoft: How to correct a #N/A error","https://support.microsoft.com/en-us/excel/how-to-correct-a-n-a-error")],
 "excel-formula-errors-copilot-fix"),
article("/ai-accounting/ai-for-content-creators/","/ai-accounting/","AI for Accounting",
 "AI for content creators: sponsorships, 1099s and expenses",
 "AI for content creators: sponsorships, 1099s and expenses",
 "AI for content creators: log brand deals, ad revenue and product trades, match income to your 1099s, and sort creator expenses before tax time.",
 "2026-12-16",
 "Brand deals pay by wire, platforms pay by deposit, an affiliate pays through an app, and a company sent you a camera &ldquo;for a post.&rdquo; Come January, you&rsquo;re not sure what you earned.",
 '''<div class="callout"><b>Quick answer.</b> Content creators can use AI to turn deposits, payouts and brand-deal emails into one income log: who paid, how, for what, and how much. Match that log to every 1099 you receive, but report all of it: the IRS says you must report income whether or not you get a Form 1099-K. Then sort your expenses into categories. <b>AI organizes the records; the contracts and statements are the proof.</b></div>

<h2>Your creator income comes from everywhere</h2>
<p>AdSense, a platform creator fund, three brand deals, two affiliate programs, a course on a payment app. Each pays on its own schedule, in its own way. <b>Your bank shows deposits. It doesn&rsquo;t show what each one was.</b></p>

<h2>And the 1099s don&rsquo;t add up to your income</h2>
<p>One brand sends a 1099-NEC. Another doesn&rsquo;t. A payment app may send a 1099-K. Some of your income never shows up on any form, and you wonder if it counts.</p>

<h2>What messy creator books cost you</h2>
<ul>
<li><b>Self-employment tax.</b> If your net earnings from self-employment are $400 or more, you file Schedule SE. The rate is 15.3% (12.4% Social Security, 2.9% Medicare); for 2026 the Social Security part applies to the first $184,500.</li>
<li><b>Unreported trades.</b> When goods or services are exchanged, the IRS says their fair market value is income in the year you receive them, generally reported on Schedule C if it&rsquo;s from your business. If a brand gives you products in exchange for content, ask your preparer how that applies to your deal.</li>
<li><b>Missed deductions.</b> Gear, software, editing help and ads cut your profit only if you can show them.</li>
</ul>

<h2>Picture this instead</h2>
<p>Once a month, you paste your deposits and deal emails into an AI chat and get one clean table. In January, every 1099 matches a line in your log, every trade has a value written down, and your expenses are already sorted. <b>Your preparer gets numbers, not screenshots.</b></p>

<h2>Which 1099s do content creators get?</h2>
<table>
<tr><th>Form</th><th>When you may get one (2026 rules)</th></tr>
<tr><td>1099-NEC</td><td>A brand or business paid you $2,000 or more for services (the threshold for payments after 2025)</td></tr>
<tr><td>1099-K</td><td>A payment app or marketplace paid you more than $20,000 across more than 200 transactions (you may get one below that too)</td></tr>
<tr><td>1099-MISC</td><td>Royalties of $10 or more, among other types</td></tr>
</table>
<p><b>Payments made by card or through a payment network are reported on 1099-K, not 1099-NEC,</b> so the same brand money won&rsquo;t appear on both. And no form at all doesn&rsquo;t mean no income.</p>

<h2>The monthly creator log: track sponsorships with AI</h2>
<p>This works in ChatGPT, Claude, Gemini or Copilot. You don&rsquo;t need to be technical. Remove account numbers and anything personal first; see our <a href="/ai-accounting/financial-data-safety-ai/">data safety guide</a>.</p>
<ol>
<li><b>Export the month&rsquo;s deposits</b> from your business account and payout reports from each platform.</li>
<li><b>Copy key details</b> from each brand deal: brand, deliverables, cash amount, products received and their retail value.</li>
<li><b>Run Prompt 1</b> and paste the table into your yearly sheet.</li>
<li><b>Run Prompt 2</b> on your card and bank charges.</li>
<li><b>In January,</b> match each 1099 to your log.</li>
</ol>

<div class="callout"><b>Prompt 1: income log.</b><br>
Here are my deposits for [month] and my notes on brand deals and product trades. Build a table: Date, Payer, Type (sponsorship, ad revenue, affiliate, platform payout, product sales, product received in a trade), Payment method (wire/ACH, payment app, platform payout, card), Amount. For products received in a trade, put the value I wrote down and mark it TRADE. Flag any deposit you can&rsquo;t match to a payer as UNKNOWN. Flag transfers between my own accounts so they aren&rsquo;t counted as income. Total by type.</div>

<div class="callout"><b>Prompt 2: creator expenses.</b><br>
Sort these business charges into: Equipment and gear, Software and subscriptions, Contractors (editors, designers), Advertising, Props and supplies, Travel, Phone and internet, Other. Mark anything that could be personal as REVIEW. Total each category. List each contractor&rsquo;s total for the year so far.</div>

<div class="callout"><b>Example (made-up data).</b> A cooking creator runs Prompt 1 for October.<br>
<b>Sponsorships:</b> $4,500 (two brands, by ACH). <b>Ad revenue:</b> $1,320. <b>Affiliate:</b> $410 through a payment app.<br>
<b>Trade:</b> a stand mixer for one video; she records its value at $449 from the brand&rsquo;s listed price and flags it for her preparer.<br>
<b>Flags:</b> a $600 transfer from her savings marked as a transfer, not income.<br>
<b>Total cash income:</b> $6,230.</div>

<h2>How to check your creator books</h2>
<ol>
<li><b>Deposits tie out.</b> Cash income in your log plus transfers equals total deposits for the month.</li>
<li><b>1099s match.</b> Each 1099-NEC total should equal that brand&rsquo;s non-card payments in your log. If a form is higher, find out why before you file.</li>
<li><b>Every UNKNOWN is resolved</b> from an email, invoice or payout report.</li>
<li><b>Contractors you paid:</b> anyone over $2,000 for services may need a 1099-NEC from you. See <a href="/deductions/collect-w9-contractors-ai/">collecting W-9s with AI</a>.</li>
</ol>
<p><b>AI sorts and totals. Your contracts, payout reports and bank statements are the record.</b></p>

<div class="callout"><b>State note.</b> States tax creator income too, and some have their own estimated payments. California, for example, has its own schedule; see our <a href="/estimated-taxes/quarterly-estimated-taxes-california/">California estimated tax guide</a>. Check your state tax agency.</div>

<h2>Log one month today</h2>
<p>Start with November. Then set money aside with <a href="/ai-accounting/estimate-quarterly-taxes-with-ai/">estimating quarterly taxes with AI</a>, and keep business and personal apart with <a href="/ai-accounting/separate-business-personal-expenses-ai/">this guide</a>. Rather have your books kept for you?</p>''',
 "Want every deal, payout and expense recorded and reconciled each month? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: Understanding your Form 1099-K","https://www.irs.gov/businesses/understanding-your-form-1099-k"),
  ("IRS: Topic no. 420, Bartering income","https://www.irs.gov/taxtopics/tc420"),
  ("IRS: Self-employment tax (Social Security and Medicare taxes)","https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes"),
  ("IRS: Instructions for Forms 1099-MISC and 1099-NEC (Rev. December 2026)","https://www.irs.gov/pub/irs-pdf/i1099mec.pdf")],
 "ai-for-content-creators"),
article("/ai-accounting/ai-bookkeeping-mistakes/","/ai-accounting/","AI for Accounting",
 "Common AI bookkeeping mistakes, and how to catch them",
 "Common AI bookkeeping mistakes, and how to catch them",
 "Common AI bookkeeping mistakes: transfers counted as income, duplicates, guessed categories and made-up totals. How to catch each one in 20 minutes.",
 "2026-12-17",
 "AI sorted a month of transactions in seconds. It looked great. Then your profit came out $4,000 higher than your bank account says it could be.",
 '''<div class="callout"><b>Quick answer.</b> The most common AI bookkeeping mistakes are counting transfers between your own accounts as income, recording the same expense twice, guessing a category without a receipt, mixing in personal spending, and stating totals that don&rsquo;t add up. Catch them with four checks: reconcile to the bank statement, hunt for duplicates, review every low-confidence line against the receipt, and recompute totals yourself.</div>

<h2>AI bookkeeping mistakes look like finished work</h2>
<p>An AI chat or your software&rsquo;s AI gives you a tidy table, every row categorized, totals at the bottom. It reads like it&rsquo;s done. <b>Confident formatting isn&rsquo;t the same as correct numbers.</b></p>

<h2>And you can&rsquo;t tell which rows are wrong</h2>
<p>Ninety rows look fine. Three are wrong. Nothing marks them, and you don&rsquo;t have time to recheck all ninety-three.</p>

<h2>What these mistakes cost you</h2>
<ul>
<li><b>You own the return.</b> The IRS says taxpayers are ultimately responsible for all the information on their federal return, regardless of who prepares it. That includes what an AI tool sorted.</li>
<li><b>Wrong income.</b> Money a friend paid you back for a shared bill isn&rsquo;t taxable income, per the IRS. Count it, and you overpay. Miss real income, and you underreport.</li>
<li><b>Weak support.</b> The IRS says expense records should show the payee, amount, proof of payment, date and a description. A category an AI guessed is none of those.</li>
</ul>

<h2>Picture this instead</h2>
<p>AI does the first pass. You spend 20 minutes on four checks, fix the handful of rows they surface, and close the month knowing the numbers tie to the bank. <b>Fast and right, not just fast.</b></p>

<h2>The 6 most common AI bookkeeping mistakes</h2>
<table>
<tr><th>Mistake</th><th>What it looks like</th><th>How to catch it</th></tr>
<tr><td>Transfers counted as income or expense</td><td>Moving $2,000 from savings to checking shows up as &ldquo;revenue&rdquo;</td><td>List every transaction between your own accounts; each should be a transfer, not income or expense</td></tr>
<tr><td>Duplicates</td><td>A bill you entered by hand plus the same payment from the bank feed</td><td>Sort by amount and date; look for pairs</td></tr>
<tr><td>Guessed categories</td><td>&ldquo;Amazon&rdquo; always becomes Office Supplies</td><td>Check low-confidence and vague-payee lines against the receipt</td></tr>
<tr><td>Personal spending mixed in</td><td>Groceries on the business card categorized as Meals</td><td>Keep a separate business account; the IRS advises using it for business only</td></tr>
<tr><td>Personal repayments as income</td><td>A roommate&rsquo;s share of rent counted as sales</td><td>Mark personal payments as non-business in payment apps</td></tr>
<tr><td>Made-up or wrong totals</td><td>The chat&rsquo;s total is $312 off from the sum of its own rows</td><td>Recompute every total in a spreadsheet</td></tr>
</table>

<h2>How to catch AI bookkeeping mistakes: the 4-check close</h2>
<ol>
<li><b>Reconcile.</b> Your books&rsquo; ending balance for each account matches the statement. Our <a href="/ai-accounting/ai-bank-reconciliation/">AI bank reconciliation guide</a> walks through it.</li>
<li><b>Duplicate hunt.</b> Run the prompt below, then confirm each pair yourself.</li>
<li><b>Low-confidence review.</b> Every row the AI or your software marked uncertain, every vague payee, every round number. Check the receipt.</li>
<li><b>Recompute.</b> Totals by category in a spreadsheet, not in the chat. Income minus expenses should match your profit and loss report.</li>
</ol>

<div class="callout"><b>Prompt: audit my month.</b><br>
Here are this month&rsquo;s categorized transactions: date, payee, amount, account, category. Don&rsquo;t recategorize anything yet. List: (1) possible duplicates (same amount within 5 days), (2) likely transfers between my own accounts recorded as income or expense, (3) payees that could be personal, (4) any category where the payee doesn&rsquo;t obviously fit, and (5) the total of each category. I&rsquo;ll check each item against my receipts. Mark anything you&rsquo;re unsure about.</div>

<div class="callout"><b>Example (made-up data).</b> A dog-walking business audits November: 118 transactions.<br>
<b>Transfer:</b> $2,500 from savings recorded as income. Fixed.<br>
<b>Duplicate:</b> a $189 insurance payment entered by hand and again from the bank feed. One removed.<br>
<b>Personal:</b> $76 at a grocery store, categorized as Supplies. Moved to owner draw.<br>
<b>Total check:</b> the chat said expenses were $3,904; the spreadsheet said $3,592. The spreadsheet matched the rows.<br>
<b>Result:</b> income $10,014 &minus; $2,500 = $7,514; expenses $3,592 &minus; $189 &minus; $76 = $3,327. Profit drops from $6,110 to $4,187 and now ties to the bank.</div>

<h2>What AI can&rsquo;t fix for you</h2>
<p>It can&rsquo;t see a receipt you didn&rsquo;t keep, know whether a lunch was business, or decide a tax treatment. The IRS says to keep records until the period of limitations for the return runs out, generally 3 years. <b>AI speeds up sorting. Records and reconciling keep it honest.</b> Before you paste data into a chat, read our <a href="/ai-accounting/financial-data-safety-ai/">data safety guide</a>.</p>

<div class="callout"><b>State note.</b> These checks work in every state. If you file a state return or pay state estimated tax (California has its own schedule), fixing these errors changes those numbers too.</div>

<h2>Run the 4 checks this month</h2>
<p>Start with your next month-end. For a full routine, see the <a href="/bookkeeping/monthly-close-checklist-ai/">monthly close checklist</a> and <a href="/ai-accounting/separate-business-personal-expenses-ai/">separating business and personal expenses with AI</a>. Rather have someone run every check for you?</p>''',
 "Want every account reconciled and every AI suggestion reviewed each month? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: What kind of records should I keep","https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep"),
  ("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583"),
  ("IRS: Understanding your Form 1099-K","https://www.irs.gov/businesses/understanding-your-form-1099-k"),
  ("IRS: Tips for choosing a tax professional","https://www.irs.gov/newsroom/tips-for-choosing-a-tax-professional")],
 "ai-bookkeeping-mistakes"),
article("/deductions/client-gift-deduction-25-limit-ai/","/deductions/","Deductions",
 "Client gift deduction: the $25 rule, tracked with AI",
 "Client gift deduction: the $25 rule, tracked with AI",
 "Client gift deduction: the IRS lets you deduct up to $25 per person per year. What counts, what doesn't, and an AI prompt to track holiday gifts.",
 "2026-12-18",
 "You&rsquo;re sending holiday gifts to your best clients. Wine, gift baskets, a nice candle. You assume it&rsquo;s all a business expense. Most of it isn&rsquo;t.",
 '''<div class="callout"><b>Quick answer.</b> The IRS lets you deduct no more than <b>$25 per person per year</b> for business gifts. Engraving, packing and shipping generally don&rsquo;t count toward the $25. Small branded items costing $4 or less that you hand out regularly aren&rsquo;t counted at all. Keep a record of each gift&rsquo;s business purpose, description, cost and date. AI can build that log and apply the $25 cap per person for you.</div>

<h2>You don&rsquo;t know how much of your gift budget is deductible</h2>
<p>You spent $1,200 on client gifts this December. It feels like marketing. On your return, it might be worth a fraction of that. <b>The $25 limit is per person for the year, not per gift.</b></p>

<h2>And your gift records are a receipt pile</h2>
<p>One order for 20 baskets, a shipping charge, three bottles bought separately, a gift card for your contractor. Nothing says who got what, or why.</p>

<h2>What getting gifts wrong costs you</h2>
<ul>
<li><b>Overclaiming.</b> Deduct the full $90 basket and you&rsquo;ve claimed $65 the rule doesn&rsquo;t allow, for each person.</li>
<li><b>Entertainment instead of gift.</b> The IRS says an item that could be either a gift or entertainment is generally treated as entertainment, which isn&rsquo;t deductible. Tickets you attend with the client are the classic case.</li>
<li><b>No record, no deduction.</b> The IRS expects timely records of the business purpose, a description, the amount and the date.</li>
</ul>

<h2>Picture this instead</h2>
<p>You keep a simple gift log as you send. In January, AI totals it by person, caps each at $25, splits out shipping, and gives you one deductible number. <b>Your preparer gets a clean line, not a shoebox of gift receipts.</b></p>

<h2>What counts toward the $25 client gift limit?</h2>
<table>
<tr><th>Item</th><th>Toward the $25?</th></tr>
<tr><td>The gift itself (basket, wine, gift card)</td><td>Yes</td></tr>
<tr><td>Engraving, packing, shipping</td><td>No, if it doesn&rsquo;t add substantial value</td></tr>
<tr><td>Branded items costing $4 or less, engraved with your business name, handed out regularly</td><td>Not counted</td></tr>
<tr><td>Gifts you and your spouse both give the same person</td><td>Treated as one giver: $25 total</td></tr>
<tr><td>Event tickets you attend with the client</td><td>Generally entertainment, not a gift (not deductible)</td></tr>
<tr><td>Packaged food or drink given for the client to enjoy later</td><td>Treated as a gift, per IRS Publication 463</td></tr>
</table>

<h2>The gift log method: track client gifts with AI</h2>
<p>This works in ChatGPT, Claude, Gemini or Copilot. Use first names or client labels; no addresses. See our <a href="/ai-accounting/financial-data-safety-ai/">data safety guide</a>.</p>
<ol>
<li><b>Log each gift when you send it:</b> recipient, business relationship, what it was, cost, shipping or engraving, date.</li>
<li><b>Keep the receipt</b> or order confirmation with the log.</li>
<li><b>In January, run the prompt</b> on the whole year.</li>
<li><b>Record the result</b> in your books: the deductible amount as gifts, the rest as nondeductible.</li>
</ol>

<div class="callout"><b>Prompt: cap my business gifts.</b><br>
Here is my 2026 business gift log: recipient, business relationship, item, item cost, shipping/packing/engraving cost, date. Apply the IRS business gift rule: for each recipient, total the item costs and allow no more than $25 for the year. Keep shipping, packing and engraving separate as incidental costs. Treat gifts from me and my spouse to the same person as one giver. Flag any item that looks like entertainment (tickets, events I attended) and leave it out. Show a table by recipient: item total, allowed gift amount, incidental costs, nondeductible amount. Then total each column.</div>

<div class="callout"><b>Example (made-up data).</b> A small marketing agency sends holiday gifts.<br>
<b>12 clients:</b> a $60 basket each, plus $14 shipping each.<br>
<b>Math:</b> gifts allowed 12 &times; $25 = $300. Shipping 12 &times; $14 = $168, kept separate as incidental. Nondeductible: 12 &times; ($60 &minus; $25) = $420.<br>
<b>Flagged:</b> two concert tickets the owner attended with a client, left out as entertainment.<br>
<b>Also:</b> 200 pens engraved with the agency&rsquo;s name at $2.10 each, handed out regularly at events, not counted toward anyone&rsquo;s $25.</div>

<h2>How to check your gift numbers</h2>
<ol>
<li><b>Recompute one recipient</b> by hand: item total, then the $25 cap.</li>
<li><b>Tie the log to receipts.</b> Total spend in the log should equal your gift receipts plus shipping charges.</li>
<li><b>Review every flag.</b> Decide gift or entertainment from what actually happened, not the label.</li>
<li><b>Keep the log and receipts</b> with your tax records.</li>
</ol>
<p><b>AI applies the cap. The log and receipts prove it.</b> Gifts to employees and anything unusual are different questions; ask your preparer.</p>

<div class="callout"><b>State note.</b> Many states start from federal business income, but some adjust it. In California and elsewhere, check your state tax agency&rsquo;s instructions before you rely on the federal figure for a state return.</div>

<h2>Start your log with this year&rsquo;s gifts</h2>
<p>Write down what you&rsquo;ve already sent while you remember. For related rules, see our <a href="/deductions/business-meal-deduction-ai/">business meal deduction guide</a> and how to <a href="/ai-accounting/find-missed-deductions-with-ai/">find missed deductions with AI</a>. For year-end, use the <a href="/bookkeeping/year-end-bookkeeping-checklist-ai/">year-end bookkeeping checklist</a>. Rather have it tracked for you?</p>''',
 "Want gifts, meals and every expense recorded and reviewed each month? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: Are business gifts deductible? (FAQ)","https://www.irs.gov/faqs/small-business-self-employed-other-business/income-expenses/income-expenses-8"),
  ("IRS: Publication 463, Travel, Gift, and Car Expenses","https://www.irs.gov/publications/p463")],
 "client-gift-deduction-25-limit-ai"),
article("/ai-accounting/bookkeeping-routine-sop-with-ai/","/ai-accounting/","AI for Accounting",
 "How to write a bookkeeping routine (SOP) with AI",
 "How to write a bookkeeping routine (SOP) with AI",
 "Write a bookkeeping routine (SOP) with AI: weekly, monthly, quarterly and yearly tasks, 2027 tax dates, and a prompt that turns your notes into steps.",
 "2026-12-21",
 "You keep your books in bursts. A burst in April, another in October, a panic in January. Every time, you relearn where everything is and what you did last time.",
 '''<div class="callout"><b>Quick answer.</b> A bookkeeping routine (SOP, standard operating procedure) is a one-page checklist of what you do weekly, monthly, quarterly and yearly to keep your books current. Give AI your accounts, tools and habits, and it can draft the checklist in minutes. You then test it for one month and fix what&rsquo;s missing. The core: weekly categorizing and receipts, monthly reconciling, quarterly estimated taxes, yearly close and records.</div>

<h2>Your bookkeeping happens in bursts</h2>
<p>Nothing is written down, so every session starts with &ldquo;where was I?&rdquo; <b>A routine you can follow half-asleep beats a system you have to remember.</b></p>

<h2>And no one else could do it if you couldn&rsquo;t</h2>
<p>If you got sick in March, or hired help in June, would anyone know which accounts to reconcile, where receipts go, or when estimated tax is due? Right now it lives in your head.</p>

<h2>What having no routine costs you</h2>
<ul>
<li><b>Deadlines.</b> The fourth 2026 estimated tax payment is due January 15, 2027. The 2026 Form 1040 and the first 2027 estimated payment are both due April 15, 2027. Then June 15 and September 15, 2027.</li>
<li><b>Records that don&rsquo;t hold up.</b> The IRS says expense records should show the payee, the amount, proof of payment, the date and a description. That&rsquo;s easy weekly and hard a year later.</li>
<li><b>Messy accounts.</b> The IRS advises keeping a business account separate from your personal one and using it only for business. A routine makes that a habit, not a hope.</li>
</ul>

<h2>Picture this instead</h2>
<p>Friday afternoon, you open one page, tick off six boxes in 20 minutes, and close the laptop. The first week of each month adds four more. <b>Your books are never more than a week behind.</b></p>

<h2>A bookkeeping routine template</h2>
<table>
<tr><th>When</th><th>Tasks</th></tr>
<tr><td>Weekly</td><td>Categorize new transactions. Match receipts. Log mileage. Send invoices and follow up on late ones.</td></tr>
<tr><td>Monthly</td><td>Reconcile every bank and card account to its statement. Review the profit and loss. Move tax money to savings. File statements.</td></tr>
<tr><td>Quarterly</td><td>Figure and pay estimated tax. Review the year-to-date profit and loss against last year.</td></tr>
<tr><td>Yearly</td><td>Close the year. Collect W-9s and send 1099s. Hand records to your preparer. Archive the year&rsquo;s records.</td></tr>
</table>

<h2>Write your bookkeeping SOP with AI in 4 steps</h2>
<ol>
<li><b>Describe your setup</b> in plain notes: accounts, software, how you get paid, who you pay, where receipts live.</li>
<li><b>Run the prompt below.</b> It turns your notes into a checklist with times and &ldquo;done when&rdquo; lines.</li>
<li><b>Follow it for one month</b> exactly as written. Note every step that was missing or unclear.</li>
<li><b>Run it again</b> with your notes, and save the final version where you work.</li>
</ol>

<div class="callout"><b>Prompt: draft my bookkeeping routine.</b><br>
I run [type of business] as a [sole proprietor / LLC]. Accounts: [list bank and card accounts, no numbers]. Software: [bookkeeping app or spreadsheet]. I get paid by [methods]. I pay [contractors, vendors]. Receipts live in [place]. Write a one-page bookkeeping routine with weekly, monthly, quarterly and yearly sections. For each task, give: the step, where to do it, about how long it takes, and a &ldquo;done when&rdquo; line I can check (for example, &ldquo;difference is $0.00&rdquo;). Put the 2027 federal estimated tax dates (April 15, June 15, September 15) and the January 15, 2027 payment in the quarterly section. Don&rsquo;t add tasks for things I didn&rsquo;t mention; list them separately as questions.</div>

<div class="callout"><b>Example (made-up data).</b> A solo house cleaner with one checking account, one card, payments by app and check.<br>
<b>Weekly (15 minutes):</b> categorize app payouts and card charges; photo receipts for supplies; log miles between clients.<br>
<b>Monthly (40 minutes):</b> reconcile checking and card; done when both differences are $0.00. Move 25% of profit to a tax savings account (her own choice; the AI flagged it as a question for her preparer).<br>
<b>Questions the AI listed:</b> Do I pay anyone who needs a 1099? Do I collect sales tax?</div>

<h2>How to check your routine works</h2>
<ol>
<li><b>Every account appears</b> in the monthly reconcile step. Compare against your bank logins.</li>
<li><b>Every deadline is on a calendar,</b> not just in the document.</li>
<li><b>&ldquo;Done when&rdquo; lines are testable.</b> &ldquo;Review books&rdquo; isn&rsquo;t; &ldquo;difference is $0.00&rdquo; is.</li>
<li><b>Someone else could follow it.</b> Hand it to a friend and ask what&rsquo;s unclear.</li>
</ol>
<p><b>AI writes the first draft. One real month makes it yours.</b> Keep the records the routine produces until the period of limitations for that year&rsquo;s return runs out, generally 3 years, per IRS Publication 583.</p>

<div class="callout"><b>State note.</b> Add your state&rsquo;s dates to the quarterly section. California&rsquo;s estimated payments, for example, follow their own uneven schedule; see our <a href="/estimated-taxes/quarterly-estimated-taxes-california/">California estimated tax guide</a>.</div>

<h2>Write yours this week</h2>
<p>Start with your accounts list and the prompt. For the monthly steps, see <a href="/ai-accounting/ai-bank-reconciliation/">AI bank reconciliation</a> and <a href="/ai-accounting/ai-receipt-scanning/">AI receipt scanning</a>; for the yearly ones, the <a href="/bookkeeping/year-end-bookkeeping-checklist-ai/">year-end checklist</a>. Rather have the routine run for you?</p>''',
 "Want the whole routine run for you every month? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: What kind of records should I keep","https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep"),
  ("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583"),
  ("IRS: Publication 509 (2027), Tax Calendars","https://www.irs.gov/pub/irs-pdf/p509.pdf")],
 "bookkeeping-routine-sop-with-ai"),
article("/ai-accounting/ai-for-online-sellers-payouts/","/ai-accounting/","AI for Accounting",
 "AI for online sellers: reconciling platform payouts",
 "AI for online sellers: reconciling platform payouts",
 "AI for online sellers: turn platform payout reports into gross sales, fees and refunds, match them to your bank and your 1099-K, and book them right.",
 "2026-12-22",
 "Your shop sold $9,000 last month. Your bank got $7,575. The platform&rsquo;s payout report runs 40 pages, and your bookkeeping shows one line: &ldquo;Deposit.&rdquo;",
 '''<div class="callout"><b>Quick answer.</b> A platform payout is net: gross sales minus fees, refunds, shipping labels and other deductions. To book it right, record gross sales as income and each deduction separately, then check that they net to the deposit. AI can turn a payout report into that breakdown in minutes. It matters at tax time: the IRS says the gross amount on Form 1099-K isn&rsquo;t reduced by fees, refunds, shipping or credits, so your records have to show them.</div>

<h2>Your payouts don&rsquo;t match your sales</h2>
<p>Every platform takes its cut before you see the money. If you book deposits as sales, your income is too low, and every fee you paid disappears. <b>Deposits are the end of the math, not the start.</b></p>

<h2>And your 1099-K says you made more than you did</h2>
<p>In January a 1099-K arrives with a number much bigger than your bank deposits. It looks wrong. It usually isn&rsquo;t; it&rsquo;s gross.</p>

<h2>What booking net deposits costs you</h2>
<ul>
<li><b>A gap with your 1099-K.</b> The IRS says the gross amount in box 1a isn&rsquo;t reduced by fees, credits, refunds, shipping or discounts. You use your records to account for them.</li>
<li><b>No proof for fees.</b> Without the payout reports, you can&rsquo;t show what the platform kept.</li>
<li><b>Income you can&rsquo;t ignore.</b> You must report income whether or not you get a Form 1099-K. Platforms report on 2026 payments over $20,000 across more than 200 transactions, but you may get one below that too.</li>
</ul>

<h2>Picture this instead</h2>
<p>Once a month, you download each platform&rsquo;s payout report and get a five-line summary: gross sales, fees, refunds, shipping, net. The net matches your bank to the cent. <b>In January, your gross sales already match your 1099-K.</b></p>

<h2>The payout breakdown: reconcile platform payouts with AI</h2>
<p>This works in ChatGPT, Claude, Gemini or Copilot. You don&rsquo;t need to be technical. Remove buyer names and addresses; order numbers are enough. See our <a href="/ai-accounting/financial-data-safety-ai/">data safety guide</a>.</p>
<ol>
<li><b>Download the month&rsquo;s payout or settlement report</b> from each platform (CSV if offered).</li>
<li><b>Export the same month&rsquo;s deposits</b> from your bank.</li>
<li><b>Run the prompt</b> for each platform.</li>
<li><b>Book one entry per payout:</b> gross sales as income, refunds as returns, fees and shipping as expenses, net to the bank.</li>
<li><b>Keep the reports</b> with your records.</li>
</ol>

<div class="callout"><b>Prompt: break down my payouts.</b><br>
Here is my [platform] payout report for [month] and my bank deposits from [platform] for the same month. For each payout, list: payout date, gross sales, refunds, platform fees (by type), shipping labels, other deductions, and net payout. Check that gross minus every deduction equals net. Then match each net payout to a bank deposit by date and amount. List any payout with no deposit, any deposit with no payout, and any payout that doesn&rsquo;t net correctly. Total each column for the month. Don&rsquo;t estimate missing amounts.</div>

<div class="callout"><b>Example (made-up data).</b> A handmade candle shop on one marketplace, November.<br>
<b>Gross sales:</b> $9,000. <b>Refunds:</b> $310. <b>Fees:</b> $720. <b>Shipping labels:</b> $370. <b>Other deductions:</b> a $25 ad charge taken from one payout.<br>
<b>Net:</b> $9,000 &minus; $310 &minus; $720 &minus; $370 &minus; $25 = $7,575, matching four bank deposits.<br>
<b>Booked:</b> income $9,000; returns $310; selling fees $720; shipping $370; advertising $25. Bank: $7,575.<br>
<b>Without the breakdown:</b> she&rsquo;d have booked $7,575 of sales and missed $1,425 of costs and refunds.</div>

<h2>How to check your payout books</h2>
<ol>
<li><b>Net ties to the bank.</b> Every payout matches a deposit, to the cent.</li>
<li><b>Gross ties to the platform.</b> Your monthly gross equals the platform&rsquo;s sales report for the same dates.</li>
<li><b>Year-end ties to the 1099-K.</b> Your yearly gross by platform should be close to box 1a. If your total is lower, find the gap before you file.</li>
<li><b>If the 1099-K is wrong,</b> the IRS says to contact the filer named on the form for a corrected one; the IRS can&rsquo;t correct it.</li>
</ol>
<p><b>AI breaks down the payout. The platform&rsquo;s report is the record.</b> On Schedule C, report gross receipts on line 1 and sales returns and allowances on line 2, as the 2026 instructions say; ask your preparer how to present fees.</p>

<div class="callout"><b>State note.</b> Sales tax works differently by state, and some marketplaces collect it for you. If your payout report shows sales tax collected, keep it out of your income and check your state tax agency&rsquo;s rules for online sellers.</div>

<h2>Break down one payout today</h2>
<p>Start with last month&rsquo;s report. For the bank side, see <a href="/ai-accounting/ai-bank-reconciliation/">AI bank reconciliation</a>; for the form itself, <a href="/ai-accounting/tax-appointment-prep-with-ai/">preparing for your tax appointment</a>. Rather have every payout booked for you?</p>''',
 "Want every payout broken down and every account reconciled each month? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: What to do with Form 1099-K","https://www.irs.gov/businesses/what-to-do-with-form-1099-k"),
  ("IRS: Understanding your Form 1099-K","https://www.irs.gov/businesses/understanding-your-form-1099-k"),
  ("IRS: Instructions for Schedule C (2026)","https://www.irs.gov/instructions/i1040sc")],
 "ai-for-online-sellers-payouts"),
article("/deductions/expense-or-depreciate-equipment-ai/","/deductions/","Deductions",
 "Expense or depreciate equipment? Sort it with AI",
 "Expense or depreciate equipment? Sort your purchases with AI",
 "Expense or depreciate equipment: how the IRS $2,500 de minimis safe harbor and the placed-in-service rule work, with an AI prompt to sort your buys.",
 "2026-12-23",
 "You bought a laptop, a printer and a headset this year. Your books show them all as &ldquo;Office expense.&rdquo; Some of that is right. Some of it may need to be depreciated instead, and some may not count until next year.",
 '''<div class="callout"><b>Quick answer.</b> To decide whether to expense or depreciate equipment, check three things for each purchase: its cost per item or invoice, whether you elect the IRS de minimis safe harbor (up to $2,500 per invoice or item if you don&rsquo;t have audited financial statements), and when it was placed in service. Items over the limit are usually depreciated, starting the year they&rsquo;re ready for use. AI can sort a year of purchases into those groups in minutes.</div>

<h2>The problem with &ldquo;Office expense&rdquo;</h2>
<p>Most owners book every purchase the same way. It&rsquo;s fast. But equipment follows different rules from paper and ink. If a $3,400 printer sits in office expense, your profit and loss is off for the year, and your tax return may be too.</p>
<p>The second problem is timing. You can buy something in December and not be allowed to start depreciating it until January. The IRS says depreciation begins when property is <b>placed in service</b>, meaning it is ready and available for a specific use, not when you pay for it.</p>
<p>So December purchases get tricky. You rush to buy before year-end, the box sits unopened, and the date that counts moves to next year.</p>

<h2>The rules that decide expense or depreciate equipment</h2>
<ol>
<li><b>The de minimis safe harbor.</b> The IRS tangible property rules let you deduct items up to <b>$2,500 per invoice or item</b> (as shown on the invoice) if you don&rsquo;t have an applicable financial statement, such as an audited statement. With one, the limit is $5,000. Most small businesses use the $2,500 limit.</li>
<li><b>You have to elect it each year.</b> The election is a statement titled &ldquo;Section 1.263(a)-1(f) de minimis safe harbor election&rdquo; attached to your timely filed original return, including extensions. It&rsquo;s annual, and the IRS says it isn&rsquo;t a change in accounting method, so no Form 3115.</li>
<li><b>Small items are supplies.</b> The IRS treats tangible property costing $200 or less as materials and supplies.</li>
<li><b>Over the limit, it&rsquo;s usually depreciated</b> from the year it&rsquo;s placed in service. There are other elections that can speed this up; ask your preparer which fits.</li>
<li><b>Mixed use gets split.</b> If you use an item for business and personal use, you can depreciate only the business share, and you must keep records of both uses.</li>
</ol>

<h2>How AI helps</h2>
<p>AI won&rsquo;t make the tax election for you. What it does well is the sorting: reading a year of transactions, pulling out anything that looks like equipment, and flagging what needs a closer look. You still check each item against the invoice. For more on categories, see <a href="/ai-accounting/ai-prompts-categorize-transactions/">AI prompts to categorize transactions</a>.</p>

<div class="callout"><b>The prompt.</b> Here are my 2026 business transactions [paste or attach an export with date, vendor, description and amount]. Find every purchase that could be equipment, furniture, a computer, a phone, a tool or software. For each one, list: date, vendor, item, amount, and a group: (A) $200 or less, (B) over $200 and up to $2,500 per item or invoice, (C) over $2,500. Flag any invoice with several items, so I can check per-item costs. Ask me for the placed-in-service date and business-use percentage of every item in group C, and of any item bought after December 1. Don&rsquo;t guess dates or percentages. Don&rsquo;t give tax advice.</div>

<div class="callout"><b>Example (made-up data).</b> A graphic designer, 2026 purchases.<br>
<b>Headset, $160:</b> group A, under $200, booked as supplies.<br>
<b>Laptop, $1,800, set up Mar 3:</b> group B, under $2,500. With the safe harbor election, it can be expensed in 2026.<br>
<b>Monitor and stand, one invoice, $2,900:</b> flagged. The invoice shows the monitor at $2,400 and the stand at $500, so each item is under the limit.<br>
<b>Large-format printer, $3,400, delivered Dec 28, installed Jan 6, 2027:</b> group C. It isn&rsquo;t ready for use until January, so depreciation starts in 2027.<br>
<b>Phone, $900, 60% business:</b> business share $540; the use split needs a record.</div>

<h2>How to check the AI&rsquo;s sort</h2>
<ol>
<li><b>Match each item to its invoice.</b> The $2,500 limit is per invoice or per item as the invoice shows it, so the invoice is the record. No invoice, no safe harbor.</li>
<li><b>Confirm placed-in-service dates</b> for anything bought late in the year. Write down when it was set up and ready to use.</li>
<li><b>Write down business-use percentages</b> for anything you also use personally, and how you worked them out.</li>
<li><b>Move the equipment out of office expense</b> in your books into the right account. See <a href="/ai-accounting/chart-of-accounts-with-ai/">building a chart of accounts with AI</a>.</li>
<li><b>Hand your preparer the list,</b> with the invoices, so the election statement and depreciation go on the return.</li>
</ol>
<p><b>AI sorts the list. The invoice and your records decide the answer.</b></p>

<div class="callout"><b>State note.</b> States don&rsquo;t always follow federal depreciation rules. California, for example, doesn&rsquo;t follow federal bonus depreciation, and its Section 179 expensing limit is $25,000, per the FTB&rsquo;s 2025 Form 3885A instructions. So your state deduction can differ from your federal one. Check your state tax agency or ask your preparer.</div>

<h2>Expense or depreciate equipment before you close the year</h2>
<p>Run the prompt on this year&rsquo;s purchases before you close your books. It fits right into a <a href="/bookkeeping/year-end-bookkeeping-checklist-ai/">year-end bookkeeping checklist</a>, and it saves your tax appointment time. See also <a href="/ai-accounting/tax-appointment-prep-with-ai/">preparing for your tax appointment with AI</a>. Rather have it sorted every month as you buy?</p>''',
 "Want equipment, supplies and every other purchase booked right each month? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: Tangible property final regulations","https://www.irs.gov/businesses/small-businesses-self-employed/tangible-property-final-regulations"),
  ("IRS: Publication 946, How to Depreciate Property","https://www.irs.gov/publications/p946"),
  ("California FTB: 2025 Instructions for Form FTB 3885A","https://www.ftb.ca.gov/forms/2025/2025-3885a-instructions.html")],
 "expense-or-depreciate-equipment-ai"),
article("/ai-accounting/quickbooks-in-claude-categorize-reconcile/","/ai-accounting/","AI for Accounting",
 "QuickBooks in Claude: categorize and reconcile safely",
 "QuickBooks in Claude: categorize and reconcile safely",
 "QuickBooks in Claude can categorize transactions and reconcile accounts. How to set it up, a prompt to use, and how to check each change before it posts.",
 "2026-12-24",
 "Your bank feed has 140 uncategorized transactions. The reconciliation is three months behind. Now an AI can do both inside a chat. That&rsquo;s fast, and that&rsquo;s the risk too.",
 '''<div class="callout"><b>Quick answer.</b> As of December 24, 2026, QuickBooks in Claude is generally available in the US on all Claude plans. Claude can categorize transactions, match them to invoices and bills, and reconcile accounts against bank statements. Intuit says each change is shown before it posts and is saved only after you approve it. Keep approvals set to ask each time, approve in small batches, and check the reconciliation against your bank statement.</div>

<h2>Why QuickBooks in Claude needs a careful setup</h2>
<p>Categorizing by hand is slow, so most owners fall behind. Then tax season comes and the books are a guess.</p>
<p>An AI that posts changes to your books fixes the speed problem. But a wrong category posted 140 times is worse than 140 transactions waiting. Claude&rsquo;s own help page says it plainly: &ldquo;Claude can make mistakes. Check each change before you approve it.&rdquo;</p>
<p>The good news: the tool is built for review. You just have to keep the review on.</p>

<h2>What&rsquo;s new</h2>
<ul>
<li><b>Generally available in the US</b> through the Claude Marketplace, per Intuit&rsquo;s announcement, on all Claude plans on web and desktop, per Claude&rsquo;s help page.</li>
<li><b>What it does:</b> categorize transactions, match them to invoices and bills, reconcile accounts against bank statements, set vendor rules, draft late-invoice reminders, and review profit and loss or cash flow.</li>
<li><b>Approval before posting.</b> Intuit says each change is shown before it posts. QuickBooks logs what changed, and a traceable ID ties each change to the conversation behind it.</li>
<li><b>Plan limits.</b> Features depend on your QuickBooks plan. The QuickBooks Free plan has no monthly fee and connects one bank account in the chat.</li>
<li><b>The older connector</b> stops working in January 2027, per Claude&rsquo;s help page. If you used it for <a href="/ai-accounting/quickbooks-chatgpt-claude-invoices/">invoices</a>, move to the new plugin.</li>
</ul>

<h2>Set it up</h2>
<ol>
<li>In Claude, go to Plugins, search &ldquo;QuickBooks,&rdquo; select Intuit QuickBooks and click Add. On Team and Enterprise plans, an Owner adds it first.</li>
<li>Sign in with your Intuit account, choose the company and select permissions.</li>
<li>In connector settings, set the tools that change your books to <b>Allow once</b>. Claude&rsquo;s help page notes that &ldquo;Always allow,&rdquo; scheduled-run permissions and Auto or Skip mode let Claude make changes without asking. Don&rsquo;t use those for your books.</li>
</ol>

<h2>Categorize one month first</h2>
<div class="callout"><b>The prompt.</b> Look at my uncategorized bank transactions for November 2026. Propose a category for each one, based on my chart of accounts and how I&rsquo;ve categorized the same vendor before. Show them in a table: date, vendor, amount, proposed category, and how sure you are. Put anything you&rsquo;re unsure about, anything that could be personal, and any transfer between my own accounts in a separate list. Don&rsquo;t post anything yet. Then we&rsquo;ll approve in batches of 10.</div>

<div class="callout"><b>Example (made-up data).</b> A dog groomer, 10 November transactions.<br>
<b>8 look right:</b> shampoo supplier as supplies, software subscription, insurance, two card-processing fees, rent, a phone bill, a fuel purchase.<br>
<b>Caught 1:</b> a $1,200 transfer to savings was proposed as &ldquo;Owner&rsquo;s draw.&rdquo; It&rsquo;s a transfer between her own accounts, not a draw.<br>
<b>Caught 2:</b> a $64 grocery store charge was proposed as supplies. The receipt shows groceries for home: personal, not a business expense.<br>
<b>Result:</b> 8 approved, 2 fixed before posting.</div>

<h2>Reconcile with QuickBooks in Claude, then check it</h2>
<ol>
<li><b>Ask Claude to reconcile</b> the account to the bank statement&rsquo;s ending date and balance.</li>
<li><b>The ending balance must match the statement</b> to the cent. If there&rsquo;s a difference, ask for the unmatched items, not a fix.</li>
<li><b>Review the change log</b> in QuickBooks after each session.</li>
<li><b>Leave closed periods closed.</b> Don&rsquo;t approve changes to a month you&rsquo;ve already reconciled or filed from.</li>
</ol>
<p>For the matching rules behind this, see <a href="/ai-accounting/quickbooks-ai-bank-matching-reconcile/">QuickBooks AI bank matching</a> and <a href="/ai-accounting/quickbooks-ai-banking-suggestions/">QuickBooks AI banking suggestions</a>.</p>
<p><b>Claude proposes. You approve. The bank statement is the proof.</b> Intuit&rsquo;s page says the content isn&rsquo;t tax advice, and Claude&rsquo;s help page says to talk to an accountant about financial or tax decisions.</p>

<div class="callout"><b>State note.</b> Categories don&rsquo;t change by state, but sales tax does. If you collect sales tax, keep it out of income and check your state tax agency&rsquo;s rules before approving any category for it.</div>

<h2>Start with one month</h2>
<p>Pick last month, one account, and approve in batches. Rather have someone approve every change for you?</p>''',
 "Want an accountant checking every change before it posts? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("Intuit: Intuit and Anthropic announce QuickBooks in Claude","https://quickbooks.intuit.com/r/news/intuit-and-anthropic-announce-quickbooks-in-claude/"),
  ("Claude Help Center: Use Intuit QuickBooks in Claude","https://support.claude.com/en/articles/18795823-use-intuit-quickbooks-in-claude"),
  ("Intuit: QuickBooks in Claude (QuickBooks Free)","https://quickbooks.intuit.com/r/product-update/quickbooks-free-in-claude/")],
 "quickbooks-in-claude-categorize-reconcile"),
article("/ai-accounting/ai-duplicate-charges-subscriptions/","/ai-accounting/","AI for Accounting",
 "Use AI to spot duplicate charges and subscription creep",
 "How to use AI to spot duplicate charges and subscription creep",
 "Use AI to spot duplicate charges and subscription creep: a prompt that scans three months of statements, a made-up example, and how to check each flag.",
 "2026-12-25",
 "You signed up for a design tool in March, a scheduling app in June and a &ldquo;free trial&rdquo; in September. You use one of them. You&rsquo;re paying for all three, and one of them billed you twice last month.",
 '''<div class="callout"><b>Quick answer.</b> To spot duplicate charges and subscription creep, export three months of card and bank transactions and ask AI to group recurring charges by vendor, flag any charge that appears twice with the same amount within a few days, and flag any price increase. Then check each flag against the statement and invoice, cancel what you don&rsquo;t use, and ask the vendor or card issuer about real duplicates.</div>

<h2>Why duplicate charges and subscription creep go unnoticed</h2>
<p>Subscriptions are small. $19 here, $49 there. None of them looks worth a phone call, so none of them gets one.</p>
<p>Then they add up. A tool you stopped using in July still bills every month. A plan that was $29 quietly becomes $35. A checkout that glitched charged you twice, and the second charge sits three lines below the first where nobody looks.</p>
<p>It&rsquo;s worse at tax time. The IRS says a business expense must be both ordinary (common and accepted in your field) and necessary (helpful and appropriate for your business). A subscription nobody uses, or a personal streaming plan on the business card, is hard to call either. And a duplicate charge that was refunded isn&rsquo;t an expense at all.</p>

<h2>What a clean subscription list looks like</h2>
<p>One list. Every recurring charge, its vendor, its amount, how often it bills, who uses it, and whether it&rsquo;s business or personal. Duplicates refunded. Unused tools canceled. Your books match your statements. That takes an AI tool about ten minutes once you have the export.</p>

<h2>The prompt</h2>
<div class="callout"><b>The prompt.</b> Here are my business card and bank transactions for September through November 2026 [paste or attach an export with date, description and amount]. Do four things. (1) List every recurring charge: vendor, amount, how often it bills, first and last date seen. (2) Flag any two charges from the same vendor with the same amount within 5 days of each other as possible duplicates. (3) Flag any recurring charge whose amount went up, with the old and new amount. (4) Flag anything that looks personal, such as streaming, groceries or gym memberships. Show totals per month for recurring charges. Don&rsquo;t guess vendor names you can&rsquo;t read; list them as unclear.</div>

<div class="callout"><b>Example (made-up data).</b> A two-person marketing studio, three months of card charges.<br>
<b>Recurring charges found:</b> 11, totaling $612 a month.<br>
<b>Possible duplicate:</b> design software, $54.99 on Nov 3 and again on Nov 4. The statement shows both posted. The vendor confirmed a billing error and refunded $54.99.<br>
<b>Price increase:</b> email tool went from $29 to $35 in October.<br>
<b>Unused:</b> a scheduling app at $16 a month; nobody had logged in since July.<br>
<b>Personal:</b> a $15.49 streaming plan on the business card.<br>
<b>After cleanup:</b> $612 &minus; $16 &minus; $15.49 = $580.51 a month of business subscriptions, plus a one-time refund of $54.99.</div>

<h2>How to check each flag</h2>
<ol>
<li><b>Duplicates: open the statement.</b> Some &ldquo;duplicates&rdquo; are a pending charge and a posted charge, or two real purchases. Only a charge that posted twice is a real duplicate. Ask the vendor first; if that fails, check your card agreement for how and by when to dispute it.</li>
<li><b>Match each charge to an invoice or receipt.</b> The IRS lists account statements, credit card receipts and statements, and invoices among the documents that support your books. Keep them with your records.</li>
<li><b>Book refunds against the original expense,</b> so the duplicate and its refund cancel out in the same account.</li>
<li><b>Move personal charges out of business expenses.</b> Record them as owner&rsquo;s draws (or as your business structure requires), and move the subscription to a personal card. See <a href="/ai-accounting/separate-business-personal-expenses-ai/">separating business and personal expenses</a>.</li>
<li><b>Cancel, then confirm.</b> After you cancel, check the next statement to make sure the charge stopped.</li>
</ol>
<p><b>AI finds the pattern. The statement and the invoice prove it.</b> For more on categories, see <a href="/ai-accounting/ai-prompts-categorize-transactions/">AI prompts to categorize transactions</a>, and for matching to the bank, <a href="/ai-accounting/credit-card-reconciliation-ai/">credit card reconciliation with AI</a>.</p>

<div class="callout"><b>State note.</b> Some software subscriptions are subject to sales tax in some states and not in others. If a vendor charges you sales tax, keep it with the expense and check your state tax agency&rsquo;s rules if you&rsquo;re unsure.</div>

<h2>Spot duplicate charges and subscription creep every quarter</h2>
<p>Run the prompt once a quarter. It takes ten minutes, and it fits into a <a href="/bookkeeping/monthly-close-checklist-ai/">monthly close checklist</a>. Rather have someone watch every charge for you?</p>''',
 "Want every charge checked against a receipt each month? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: What kind of records should I keep","https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep"),
  ("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583")],
 "ai-duplicate-charges-subscriptions"),
article("/bookkeeping/monthly-close-checklist-ai/","/bookkeeping/","Bookkeeping",
 "A monthly close checklist, with AI prompts",
 "A monthly close checklist, with AI prompts",
 "A monthly close checklist for small businesses: eight steps, an AI prompt for each hard one, a made-up example, and how to check the result.",
 "2026-12-28",
 "It&rsquo;s the 10th. You haven&rsquo;t looked at last month&rsquo;s books. You have a feeling the numbers are off, but you don&rsquo;t know where, and next month is already piling on top.",
 '''<div class="callout"><b>Quick answer.</b> A monthly close checklist is a short list you run after each month ends: bring in every transaction, categorize, reconcile every bank and card account to its statement, match receipts, review open invoices and bills, check the profit and loss, set aside tax, and lock the month. AI speeds up the categorizing, matching and review steps. The statements are still the proof.</div>

<h2>Why a monthly close checklist matters</h2>
<p>Without a close, mistakes pile up. A missed deposit in March becomes a mystery in December. A duplicate charge nobody spotted gets deducted. By tax time you&rsquo;re fixing twelve months at once.</p>
<p>And you&rsquo;re flying blind in between. If your books are three months behind, you don&rsquo;t know whether you made money last month, or how much to set aside for taxes.</p>
<p>A close fixes both. Each month gets checked once, while the details are fresh, and then it&rsquo;s done.</p>

<h2>The monthly close checklist</h2>
<ol>
<li><b>Bring everything in.</b> Make sure every bank, card, payment app and platform payout for the month is in your books.</li>
<li><b>Categorize.</b> Every transaction gets a category. Nothing left in &ldquo;uncategorized.&rdquo;</li>
<li><b>Reconcile every account.</b> Each bank and card account&rsquo;s ending balance matches its statement to the cent.</li>
<li><b>Match receipts.</b> The IRS says supporting documents like receipts, invoices and statements back up the entries in your books and on your return.</li>
<li><b>Review money owed both ways.</b> Who owes you (open invoices) and who you owe (unpaid bills).</li>
<li><b>Read the profit and loss.</b> Compare it to last month. Any big swing needs a reason.</li>
<li><b>Set aside tax.</b> If you pay estimated tax, move this month&rsquo;s share to a tax savings account.</li>
<li><b>Lock the month.</b> Close the period in your software so nobody changes it by accident, and save the statements and reports.</li>
</ol>

<h2>AI prompts for the hard steps</h2>
<div class="callout"><b>The prompt (steps 2 and 4).</b> Here are my November 2026 transactions [paste or attach] and my chart of accounts. Propose a category for each transaction. List anything you&rsquo;re unsure about, anything that looks personal, and any transfer between my own accounts separately. Then list every transaction over $75 that has no receipt matched, so I can find the receipt. Don&rsquo;t guess.</div>

<div class="callout"><b>The prompt (step 6).</b> Here are my profit and loss reports for October and November 2026. List every line that changed by more than 20% or $500, with both amounts. For each, suggest what to check: a missed transaction, a duplicate, a miscategorized charge, or a real change. Don&rsquo;t assume it&rsquo;s a real change.</div>

<div class="callout"><b>Example (made-up data).</b> A bakery closing November.<br>
<b>Reconciled:</b> checking and one card, both to the cent.<br>
<b>Receipts missing:</b> 3 charges over $75; 2 found in email, 1 still missing and noted.<br>
<b>P&amp;L swing:</b> supplies jumped from $1,900 to $3,100. The AI flagged it. One flour order was booked twice ($1,200). Fixed: supplies are $1,900 again.<br>
<b>Set aside:</b> 25% of $4,000 profit = $1,000 moved to tax savings (her own planning rate, not a rule).<br>
<b>Locked:</b> November closed on Dec 9.</div>

<h2>How to check the close</h2>
<ol>
<li><b>Every reconciliation ties out.</b> If the difference isn&rsquo;t zero, the month isn&rsquo;t closed.</li>
<li><b>Uncategorized is empty.</b></li>
<li><b>Every swing has a reason</b> written next to it.</li>
<li><b>Keep the records.</b> The IRS says to keep records for 3 years in general, 6 years if you didn&rsquo;t report income you should have (more than 25% of the gross income shown on your return), and employment tax records for at least 4 years.</li>
</ol>
<p><b>AI does the sorting. The statements close the month.</b> For the bank step, see <a href="/ai-accounting/ai-bank-reconciliation/">AI bank reconciliation</a>; for the card step, <a href="/ai-accounting/credit-card-reconciliation-ai/">credit card reconciliation with AI</a>.</p>

<div class="callout"><b>Timing note.</b> The IRS lists Jan. 15 of the following year as the due date for estimated tax on income from Sept. 1 to Dec. 31. That&rsquo;s Friday, January 15, 2027, for 2026. Close December early so you know what to pay. See <a href="/estimated-taxes/q4-estimated-payment-january-15-2027/">the Q4 estimated payment checklist</a>.</div>

<div class="callout"><b>State note.</b> If your state has its own estimated tax or sales tax filings, add them to step 7. California, for example, splits 2026 estimated tax into 30%, 40%, 0% and 30% installments, the last due January 15, 2027, per the FTB&rsquo;s Form 540-ES instructions; see <a href="/estimated-taxes/quarterly-estimated-taxes-california/">quarterly estimated taxes in California</a>.</div>

<h2>Run your first monthly close checklist this week</h2>
<p>Start with November. It takes a few hours the first time and less each month after. At year-end, add the <a href="/bookkeeping/year-end-bookkeeping-checklist-ai/">year-end bookkeeping checklist</a>. Rather have someone close every month for you?</p>''',
 "Want every month closed, reconciled and reviewed for you? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: How long should I keep records?","https://www.irs.gov/businesses/small-businesses-self-employed/how-long-should-i-keep-records"),
  ("IRS: What kind of records should I keep","https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep"),
  ("IRS: Estimated tax FAQs","https://www.irs.gov/faqs/estimated-tax"),
  ("California FTB: 2026 Instructions for Form 540-ES","https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.html")],
 "monthly-close-checklist-ai"),
article("/deductions/send-1099-nec-by-january-31/","/deductions/","Deductions",
 "Send 1099-NECs to contractors by February 1, 2027",
 "How to send 1099-NECs to your contractors by February 1, 2027",
 "How to send 1099-NECs for 2026: the $2,000 threshold, the February 1, 2027 deadline, who gets one, and an AI prompt to build your list from your books.",
 "2026-12-29",
 "You paid a designer, a bookkeeper and a handyman this year. One of them needs a 1099-NEC from you by February 1. You&rsquo;re not sure which one, and you don&rsquo;t have all their tax IDs.",
 '''<div class="callout"><b>Quick answer.</b> For 2026, you send Form 1099-NEC to each non-employee you paid <b>$2,000 or more</b> for services, and file it with the IRS. Both are usually due January 31, but January 31, 2027 is a Sunday, so the IRS lists <b>February 1, 2027</b>. Card and payment-app payments are left out (they go on Form 1099-K), and most payments to corporations are exempt. AI can build your list from your books in minutes.</div>

<h2>Why sending 1099-NECs goes wrong</h2>
<p>The list lives in your head. You remember the big contractors and forget the small ones who crossed the line in December.</p>
<p>The rules changed too. For tax years beginning after 2025, the IRS raised the 1099-NEC threshold to $2,000. Plenty of owners still use the old $600 number and send forms nobody needs, or hunt for tax IDs they don&rsquo;t need.</p>
<p>And payment method matters. The IRS says payments made by credit card or payment card, and certain third-party network payments, are reported on Form 1099-K by the payment company, not on your 1099-NEC. Pay a contractor $3,000 by card and you don&rsquo;t send a 1099-NEC for it.</p>

<h2>Who gets a 1099-NEC</h2>
<ol>
<li><b>Not your employee.</b> Box 1 covers nonemployee compensation for services: fees, commissions, and parts or materials that are incidental to the service.</li>
<li><b>$2,000 or more in 2026,</b> per the IRS&rsquo;s December 2026 instructions. The IRS says the threshold may be adjusted for inflation starting in 2027.</li>
<li><b>Paid by cash, check or bank transfer.</b> Card and payment-app payments go on Form 1099-K instead.</li>
<li><b>Not a corporation, usually.</b> Payments to corporations, including LLCs taxed as C or S corporations, generally don&rsquo;t need one. Legal services are the big exception: payments to attorneys are reported even if they&rsquo;re a corporation.</li>
</ol>
<p>You need each contractor&rsquo;s tax ID, usually from Form W-9. See <a href="/deductions/collect-w9-contractors-ai/">how to collect W-9s with AI</a> and <a href="/deductions/1099-nec-2000-threshold/">the $2,000 threshold, explained</a>.</p>

<h2>Build your list with AI</h2>
<div class="callout"><b>The prompt.</b> Here are my 2026 payments to vendors and contractors [paste or attach an export with date, payee, amount, payment method, and what it was for]. Group payments by payee and total them. Split each payee&rsquo;s total by payment method: (a) cash, check, ACH or bank transfer; (b) credit card, debit card or payment app. Using only group (a), list every payee who reached $2,000 or more. For each, show whether I have a W-9 on file [attach my W-9 list] and whether the W-9 says corporation. Flag any payee that might be an employee, any attorney, and any payee name that looks like a duplicate. Don&rsquo;t give tax advice.</div>

<div class="callout"><b>Example (made-up data).</b> A small landscaping business, 2026.<br>
<b>Designer:</b> $4,800 by bank transfer. Individual. W-9 on file. <b>Gets a 1099-NEC.</b><br>
<b>Bookkeeper:</b> $3,600, half by check and half by card. Check portion $1,800, under $2,000. <b>No 1099-NEC.</b><br>
<b>Handyman:</b> $2,150 by check, including $300 of parts for the job. Individual. W-9 missing. <b>Gets a 1099-NEC; request the W-9 now.</b><br>
<b>Equipment repair shop:</b> $5,200 by check. W-9 says S corporation. <b>Generally no 1099-NEC.</b><br>
<b>Attorney:</b> $2,500 by check. Law firm is a corporation. <b>Gets a 1099-NEC anyway</b> (legal services).</div>

<h2>Send 1099-NECs by February 1, 2027</h2>
<ol>
<li><b>Check every total against your books.</b> AI built the list; your payment records prove it.</li>
<li><b>Get missing W-9s now.</b> Publication 1099 lists a payee&rsquo;s failure to give a tax ID as a trigger for backup withholding; see it for how that works.</li>
<li><b>Count your returns.</b> If you file 10 or more information returns in total (all types combined), the IRS requires you to e-file. Our <a href="/ai-accounting/irs-iris-1099-e-filing-fire-retiring/">IRIS e-filing guide</a> covers IRIS, which the IRS calls a no-cost online way to e-file information returns.</li>
<li><b>Send the recipient copies and file with the IRS</b> by February 1, 2027.</li>
<li><b>Keep a copy</b> of every form and the payment records behind it.</li>
</ol>
<p><b>AI sorts the payments. Your records and the W-9s decide who gets a form.</b></p>

<div class="callout"><b>State note.</b> Some states require their own copy of 1099-NEC, or have their own filing program. Check your state tax agency&rsquo;s rules before you file.</div>

<h2>Start today</h2>
<p>Export your 2026 vendor payments and run the prompt. It fits into your <a href="/bookkeeping/year-end-bookkeeping-checklist-ai/">year-end bookkeeping checklist</a>. Rather have contractor payments tracked for you all year?</p>''',
 "Want contractor payments, W-9s and every account kept in order all year? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: Instructions for Forms 1099-MISC and 1099-NEC (Rev. December 2026)","https://www.irs.gov/pub/irs-pdf/i1099mec.pdf"),
  ("IRS: Publication 509 (2027), Tax Calendars","https://www.irs.gov/pub/irs-pdf/p509.pdf"),
  ("IRS: Publication 1099 (2026), General Instructions for Certain Information Returns","https://www.irs.gov/publications/p1099")],
 "send-1099-nec-by-january-31"),
article("/deductions/startup-costs-deduction-ai/","/deductions/","Deductions",
 "Startup costs deduction: sort pre-launch spending with AI",
 "Startup costs deduction: sort your pre-launch spending with AI",
 "Startup costs deduction: the IRS $5,000 rule, the $50,000 phase-down, 180-month amortization, and an AI prompt to sort what you spent before launch.",
 "2026-12-30",
 "You spent months getting ready: a logo, a website, a training course, a trip to meet suppliers. Then you opened for business in July. Now you&rsquo;re wondering if any of that spending counts.",
 '''<div class="callout"><b>Quick answer.</b> The startup costs deduction lets you elect to deduct up to <b>$5,000</b> of business start-up costs and up to $5,000 of organizational costs in the year your business begins. Each $5,000 limit is reduced by the amount your costs go over <b>$50,000</b>. The rest is amortized over <b>180 months</b>, starting the month you begin business operations. AI can sort a pile of pre-launch receipts into the right groups in minutes.</div>

<h2>Why the startup costs deduction gets missed</h2>
<p>Pre-launch spending is messy. Some of it went on a personal card. Some of it was in last year&rsquo;s bank statements. None of it is in your bookkeeping software, because you didn&rsquo;t have bookkeeping software yet.</p>
<p>So it gets forgotten, or it gets thrown into the first month&rsquo;s expenses as if the business were already open. Neither is right. The IRS says start-up costs are generally capital expenses, which is why they have their own rules.</p>

<h2>The rules, in plain words</h2>
<ol>
<li><b>Start-up costs</b> are what you spend to get ready before the business begins. The IRS gives examples: advertising, travel, surveys and training.</li>
<li><b>Organizational costs</b> are a separate group with their own $5,000 limit. Ask your preparer which of your costs belong there.</li>
<li><b>Up to $5,000 each,</b> deducted in the year your business begins, if you elect it. The IRS says you don&rsquo;t need to attach a statement to make the election for costs paid after September 8, 2008, and that once made, the election can&rsquo;t be undone.</li>
<li><b>Over $50,000, the limit shrinks.</b> The $5,000 is reduced by the amount your costs exceed $50,000.</li>
<li><b>The rest is amortized</b> evenly over 180 months, starting the month you begin business operations. It&rsquo;s reported through Form 4562.</li>
<li><b>Equipment is different.</b> Things you&rsquo;ll keep using, like a laptop, are usually depreciated once placed in service. See <a href="/deductions/expense-or-depreciate-equipment-ai/">expense or depreciate equipment</a>.</li>
</ol>

<h2>Sort your startup costs with AI</h2>
<div class="callout"><b>The prompt.</b> My business began operations on [date]. Here are my transactions from before that date, from my personal and business accounts [paste or attach date, payee, amount, description]. Find everything that could be a business start-up cost. For each, list: date, payee, amount, what it was for, and a group: (A) possible start-up cost, such as advertising, travel, research or training; (B) possible organizational cost, such as fees to form the business; (C) equipment or other property I&rsquo;ll keep using; (D) probably personal. Total each group. Flag anything with no receipt. Don&rsquo;t decide what&rsquo;s deductible; I&rsquo;ll check with my preparer.</div>

<div class="callout"><b>Example (made-up data).</b> A dog trainer who opened on July 1, 2026.<br>
<b>Group A, start-up costs:</b> logo and website $2,400, certification course $3,900, supplier trip $1,100, launch ads $800. Total $8,200.<br>
<b>Group C, equipment:</b> laptop $1,600, handled separately.<br>
<b>Group D, personal:</b> a $120 dinner with family, removed.<br>
<b>The math:</b> $8,200 is under $50,000, so the full $5,000 can be deducted in 2026. The other $3,200 is amortized over 180 months: about $17.78 a month, or $106.67 for July through December 2026.<br>
<b>If she&rsquo;d spent $53,000:</b> the $5,000 limit would shrink by $3,000, to $2,000.</div>

<h2>How to check the AI&rsquo;s sort</h2>
<ol>
<li><b>Confirm your start date.</b> The date your business began operations sets the deduction year and the first month of amortization.</li>
<li><b>Match every item to a receipt</b> or statement. Pre-launch costs on personal cards still need proof.</li>
<li><b>Recheck the totals</b> and the $50,000 test yourself.</li>
<li><b>Record it in your books</b> as an opening entry, so your first year&rsquo;s numbers are complete. See <a href="/ai-accounting/catch-up-bookkeeping-with-ai/">catch-up bookkeeping with AI</a>.</li>
<li><b>Give your preparer the list</b> with receipts, grouped A to D.</li>
</ol>
<p><b>AI sorts the receipts. The receipts, your start date and your preparer decide the deduction.</b></p>

<div class="callout"><b>State note.</b> States don&rsquo;t always follow the federal rules for amortizing business costs. Check your state tax agency, or ask your preparer, before you assume your state deduction matches.</div>

<h2>Claim your startup costs deduction this tax season</h2>
<p>If you opened in 2026, run the prompt before your tax appointment. See <a href="/ai-accounting/tax-appointment-prep-with-ai/">preparing for your tax appointment with AI</a>. Rather have your first-year return prepared from your records?</p>''',
 "Opened your business in 2026? At <a href=\"CTAURL\">Computatio</a>, we prepare returns from your records and check each deduction against them, start-up costs included. Simple Return $350, Self-Employed Return $600.",
 [("IRS: Publication 583, Starting a Business and Keeping Records","https://www.irs.gov/publications/p583"),
  ("IRS: Instructions for Form 4562 (2025)","https://www.irs.gov/pub/irs-prior/i4562--2025.pdf")],
 "startup-costs-deduction-ai"),
article("/ai-accounting/claude-sheets-expense-tracker/","/ai-accounting/","AI for Accounting",
 "Claude Sheets: build an expense tracker you can check",
 "Claude Sheets: build an expense tracker you can check",
 "Claude Sheets is now on all Claude plans, including Free. Build a 3-tab expense tracker with one prompt, then check every formula and total.",
 "2026-12-31",
 "You keep receipts in a shoebox and expenses in your head. You&rsquo;ve tried a spreadsheet before, but setting up the formulas took a weekend and you gave up in February.",
 '''<div class="callout"><b>Quick answer.</b> As of December 31, 2026, Claude Sheets is generally available on all Claude plans, including Free (Claude&rsquo;s changelog, Dec 17). Claude builds a spreadsheet with tabs, formulas, formatting and drop-downs from one prompt, and outlines each cell it edits so you can track changes. Use it to build a 3-tab expense tracker, then check three formulas by hand and tie the total to your bank statement.</div>

<h2>Why a Claude Sheets expense tracker beats the blank spreadsheet</h2>
<p>A blank spreadsheet is where good intentions die. You need columns, categories, a drop-down so &ldquo;Supplies&rdquo; doesn&rsquo;t become &ldquo;supplys,&rdquo; and totals that update. Most owners never get that far.</p>
<p>The risk with letting AI build it is the opposite one: a tracker that looks finished but has a formula that skips a row. Nobody notices until tax time.</p>

<h2>What&rsquo;s new</h2>
<ul>
<li><b>Generally available Dec 17, 2026,</b> rolling out on all plans, including Free. It launched in beta on November 10 for paid plans.</li>
<li><b>What it builds:</b> sheets with multiple tabs, formulas, formatting and drop-downs, often from a single prompt.</li>
<li><b>Tracked edits:</b> when Claude edits cells, it outlines each new edit so you can see what changed.</li>
<li><b>Simple for now.</b> Claude calls the features simple, with more planned. For full Excel features, export to .xlsx or CSV.</li>
<li><b>Admins:</b> on by default for Team plans. On Enterprise, Claude says it turns on by default on January 6 for eligible organizations that haven&rsquo;t chosen a setting (Organization settings &gt; Artifacts).</li>
</ul>
<p>Earlier, we built a similar summary with <a href="/ai-accounting/chatgpt-google-sheets-expense-summary/">ChatGPT for Google Sheets</a>. What&rsquo;s new here is that the sheet lives in the chat and Claude edits it with you.</p>

<h2>The prompt</h2>
<div class="callout"><b>The prompt.</b> Build me an expense tracker sheet with three tabs. Tab 1, &ldquo;Log&rdquo;: columns for date, vendor, description, amount, category (a drop-down: Advertising, Software, Supplies, Meals, Travel, Phone and internet, Fees, Other), payment account, and &ldquo;Receipt on file&rdquo; (Yes/No drop-down). Tab 2, &ldquo;Monthly totals&rdquo;: totals by category for each month, using formulas that read the Log tab, plus a grand total. Tab 3, &ldquo;Reconcile&rdquo;: for one card account, enter the statement&rsquo;s total charges for the month, compare it to the Log&rsquo;s total for that account and month, and show the difference. Add 12 rows of made-up sample data so I can test it. Don&rsquo;t use real account numbers.</div>

<div class="callout"><b>Example (made-up data).</b> A tutoring business, November, one card.<br>
<b>Log:</b> 12 transactions totaling $1,284.60. Software $310, Advertising $425, Supplies $186.40, Phone and internet $95, Fees $38.20, Meals $230.<br>
<b>Receipts:</b> 10 of 12 marked Yes; the two No&rsquo;s are flagged.<br>
<b>Reconcile:</b> card statement total $1,324.60. Difference $40.<br>
<b>Found:</b> a $40 software charge was on the statement but missing from the log. Added; difference now $0.</div>

<h2>How to check your Claude Sheets tracker</h2>
<ol>
<li><b>Review the outlined edits.</b> Every cell Claude changed is marked. Read them before you trust the sheet.</li>
<li><b>Spot-check three formulas by hand.</b> Add one category for one month with a calculator. Check that the grand total covers every row, including the last one.</li>
<li><b>Test the drop-down.</b> Type a misspelled category and make sure the sheet rejects it.</li>
<li><b>Tie it to the statement.</b> The Reconcile tab&rsquo;s difference must be $0. If not, find the missing or extra line.</li>
<li><b>Export a copy</b> to .xlsx or CSV each month for your records.</li>
</ol>
<p><b>Claude builds the sheet. Your statement and your receipts prove it.</b> Never paste full card or bank account numbers into the chat; use the last four digits. See <a href="/ai-accounting/financial-data-safety-ai/">keeping financial data safe with AI</a>.</p>

<div class="callout"><b>State note.</b> A tracker doesn&rsquo;t change by state, but some categories might, such as sales tax you pay on supplies. If you&rsquo;re unsure how your state treats a purchase, check your state tax agency.</div>

<h2>Start your tracker today</h2>
<p>January 1 is a clean start. Build the tracker today, log January as it happens, and add it to your <a href="/bookkeeping/monthly-close-checklist-ai/">monthly close checklist</a>. For more spreadsheet ideas, see <a href="/ai-accounting/ai-excel-google-sheets-bookkeeping/">AI in Excel and Google Sheets for bookkeeping</a>. Rather have someone keep the books for you?</p>''',
 "Want every expense logged, matched to a receipt and reconciled each month? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("Claude changelog: Claude Sheets is now generally available","https://claude.com/changelog/claude-sheets-is-generally-available"),
  ("Claude: Claude Whiteboards, Claude Sheets, and Claude Data","https://claude.com/resources/articles/sheets-whiteboards-data")],
 "claude-sheets-expense-tracker"),
article("/ai-accounting/organize-tax-documents-with-ai/","/ai-accounting/","AI for Accounting",
 "How to use AI to organize your tax documents",
 "How to use AI to organize your tax documents",
 "How to organize tax documents with AI: a folder system, a prompt that builds a checklist from last year's return, and how to track forms as they arrive.",
 "2027-01-01",
 "Every February it&rsquo;s the same hunt. A 1099 in your email, another in the mail pile, a W-2 from a side job you forgot about, and a payment app form you didn&rsquo;t know existed.",
 '''<div class="callout"><b>Quick answer.</b> To organize tax documents with AI, set up one folder for 2026 with a few subfolders, ask AI to build a checklist of every form you should expect (using last year&rsquo;s return and this year&rsquo;s accounts), then tick each form off as it arrives. Most W-2s and many 1099s are due to you by February 1, 2027. The IRS says to file when you have all your tax records; for 2026 returns, that&rsquo;s due April 15, 2027.</div>

<h2>Why tax documents go missing</h2>
<p>Forms come from everywhere: employers, banks, clients, online marketplaces, payment apps. Some arrive by mail, some by email, some only inside an account you log into once a year.</p>
<p>Miss one and your return is wrong. The IRS says having organized tax records helps you file a complete and accurate return, and that you should file when you have all your tax records. A missing form often means a letter from the IRS months later.</p>

<h2>What organized looks like</h2>
<p>One folder. A checklist of every form you expect, with who sends it and how. Each form saved with a clear name the day it arrives. When the checklist is full, you&rsquo;re ready to file or to see your preparer.</p>

<h2>Step 1: Set up the folder</h2>
<ol>
<li>Create a folder called <b>Taxes 2026</b>.</li>
<li>Add subfolders: <b>Income forms</b>, <b>Business records</b>, <b>Deductions</b>, <b>Payments made</b> (like estimated tax), and <b>Prior year</b>.</li>
<li>Put last year&rsquo;s return in <b>Prior year</b>. It&rsquo;s the best map of what to expect.</li>
<li>Name every file the same way: <b>2026 - form - who sent it</b>, for example &ldquo;2026 - 1099-NEC - Client A.&rdquo;</li>
</ol>

<h2>Step 2: Organize tax documents with AI, starting from a checklist</h2>
<div class="callout"><b>The prompt.</b> Build me a checklist of tax documents to expect for my 2026 return. Here is a list of the forms on my 2025 return [type them out: form type and who sent it, no account numbers or ID numbers], and here is what changed in 2026 [new job, new client, new bank account, sold something, started a business]. Also list my accounts: banks, payment apps, online marketplaces, brokerages. For each expected form, list: form name, who sends it, how it usually arrives (mail, email, or download from the account), and a column for date received. Add a section for business records I&rsquo;ll need that don&rsquo;t come as a form, such as my profit and loss, mileage log and estimated tax payments. Don&rsquo;t include anything you&rsquo;re guessing at without marking it &ldquo;check.&rdquo;</div>

<div class="callout"><b>Example (made-up data).</b> A freelance photographer with a part-time job.<br>
<b>Expected forms:</b> W-2 from the part-time job (mail); two 1099-NECs from clients (email); a 1099 from her bank for interest (download); a form from a payment app she used for sales (download, marked &ldquo;check&rdquo;); a 1098 for her mortgage (mail).<br>
<b>Business records:</b> 2026 profit and loss, mileage log, four estimated tax payment confirmations.<br>
<b>By Feb 10:</b> 5 of 6 forms received. The payment app form hadn&rsquo;t arrived, so she logged in and found it under &ldquo;Tax documents.&rdquo;</div>

<h2>Step 3: Track forms as they arrive</h2>
<ol>
<li><b>Save each form the day it comes</b> and mark the date on the checklist.</li>
<li><b>Check each form against your records.</b> Does the 1099 from a client match what your books say they paid you? If not, ask the sender.</li>
<li><b>Look in your online accounts.</b> The IRS reminds taxpayers to gather Forms 1099 from banks and other payers, including online marketplaces and payment apps. Many of those are download-only.</li>
<li><b>Remember the income with no form.</b> Your own books are the record of what you earned. See <a href="/ai-accounting/read-profit-and-loss-with-ai/">reading your profit and loss with AI</a>.</li>
<li><b>Once the checklist is full,</b> file, or hand the folder to your preparer. See <a href="/ai-accounting/tax-appointment-prep-with-ai/">preparing for your tax appointment with AI</a>.</li>
</ol>
<p><b>AI builds the list. The forms and your books fill it.</b> Keep Social Security numbers and full account numbers out of the chat. See <a href="/ai-accounting/financial-data-safety-ai/">keeping financial data safe with AI</a>.</p>

<div class="callout"><b>Key dates.</b> The IRS 2027 tax calendar lists February 1, 2027 as the date employers give employees their 2026 W-2s and payers give recipients certain annual information statements. It lists April 15, 2027 as the due date for 2026 Form 1040, or Form 4868 for an automatic 6-month extension of time to file (not to pay).</div>

<div class="callout"><b>State note.</b> If you file a state return, add your state&rsquo;s forms to the checklist, such as state tax payment confirmations and any state-specific forms. California, for example, has its own estimated tax payments; see <a href="/estimated-taxes/quarterly-estimated-taxes-california/">quarterly estimated taxes in California</a>.</div>

<h2>Start your tax folder today</h2>
<p>It takes 15 minutes on New Year&rsquo;s Day and saves hours in March. Rather have your business records ready before the forms even arrive?</p>''',
 "Want your business books closed and ready for tax season every year? <a href=\"CTAURL\">Computatio Monthly Books</a> is $500 a month. AI does the work and an accountant reviews every account.",
 [("IRS: Take steps now to make tax filing in 2027 easier (IR-2026-140)","https://www.irs.gov/newsroom/irs-reminder-take-steps-now-to-make-tax-filing-in-2027-easier"),
  ("IRS: Publication 509 (2027), Tax Calendars","https://www.irs.gov/pub/irs-pdf/p509.pdf")],
 "organize-tax-documents-with-ai"),
]
