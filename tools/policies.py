"""Wording of the policy pages. Plain HTML, used by build.py.

Keep these true. If you ever add analytics, a form, comments, adverts, embedded
videos or anything loaded from another website, update them in the same change.
"""
UPDATED = "31 December 2026"
CONTACT = '<a href="https://www.warsaai.com/contact/">contact page on warsaai.com</a>'
GITHUB = '<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub’s privacy statement</a>'

POLICIES = [
("privacy", "Privacy", "We do not collect any information from anyone who visits this website.", f"""
<h2>What we don’t do</h2>
<ul><li>We don’t ask for your name, email address or any other details.</li>
<li>There are no accounts, sign-up or contact forms, comments, newsletters or payments.</li>
<li>We don’t use analytics, visitor counters, adverts or tracking of any kind.</li>
<li>We don’t set any cookies.</li>
<li>We have nothing about you to keep, share or sell.</li></ul>
<h2>Our hosting company</h2>
<p>This website is hosted by GitHub Pages. Like most web hosts, GitHub logs the IP address of each visitor for security purposes. GitHub does this itself. We don’t receive those logs, can’t see them and can’t switch them off. Read {GITHUB} for how it handles them.</p>
<h2>What stays on your own device</h2>
<p>If you choose Save recipe, your browser remembers that choice on your device. It isn’t sent to us or to anyone else. To remove it, unsave the recipe or clear this site’s data in your browser. Searches also run on your device, and we never see what you search for.</p>
<h2>Links to other websites</h2>
<p>Recipes link to where they were first published, such as Instagram, Facebook, YouTube and food websites. Nothing from those websites loads here. Once you follow a link, that website’s own privacy policy applies.</p>
<h2>Contact</h2>
<p>There is no contact form here. If you write to us through the {CONTACT}, you are using a separate website, and it receives the details you type there.</p>
<h2>Your rights</h2>
<p>We hold no personal information about visitors, so we have nothing to show you, correct or delete. If you’re in the UK and have a concern about privacy, you can contact the <a href="https://ico.org.uk">Information Commissioner’s Office</a>.</p>"""),

("cookies", "Cookies", "This website does not use cookies, so there is no cookie banner.", """
<h2>Saved recipes</h2>
<p>The Save recipe button uses your browser’s local storage, which is a small note kept on your own device. It holds only the reference numbers of the recipes you saved, under the name “cookbook-saved”. It is used only when you press the button, it does not identify you, and it isn’t sent to us.</p>
<h2>Remove it</h2>
<p>Unsave the recipe, or clear this site’s data in your browser settings.</p>
<h2>Other websites</h2>
<p>Websites we link to may use their own cookies once you visit them.</p>"""),

("terms", "Terms and conditions", "By using this website you agree to these terms. It is free, and for personal, non-commercial home cooking.", f"""
<h2>The recipes</h2>
<p>We are home cooks, not professional chefs, nutritionists or doctors. Many recipes are shortened from posts by other cooks, and some list only part of the original. We take care, but we can’t promise that every quantity, time, temperature or ingredient is right. Use your own judgement and check the original.</p>
<h2>Allergies and food safety</h2>
<p>You are responsible for checking ingredients and for storing, preparing and cooking food safely. Please read our <a href="allergens.html">allergens and food safety</a> page before you cook.</p>
<h2>Not health advice</h2>
<p>Words such as “healthy” or “high-protein” often come from the original recipe. Nothing here is medical or dietary advice. Speak to a doctor or dietitian about your own needs.</p>
<h2>Who owns what</h2>
<p>Our own words and the photo on our welcome page belong to us, so please ask before reusing them. Recipes, names and brands credited to others belong to their owners. Their being listed here doesn’t mean they endorse this website. See <a href="copyright.html">copyright and credits</a>.</p>
<h2>Links</h2>
<p>We link to other websites but don’t control them, and we aren’t responsible for what they contain.</p>
<h2>Our responsibility to you</h2>
<p>The website is provided as it is, and may change or be unavailable at times. As far as the law allows, we aren’t responsible for loss that comes from using it. Nothing in these terms limits responsibility that can’t legally be limited, including for death or personal injury caused by negligence, or for fraud.</p>
<h2>Changes and law</h2>
<p>We may update these terms, and the date on this page shows when. They are governed by the law of England and Wales. If you live elsewhere in the UK, you keep the protections of your local law.</p>
<h2>Contact</h2>
<p>Use the {CONTACT}.</p>"""),

("allergens", "Allergens and food safety", "Always check every ingredient yourself. We don’t test recipes for allergens and can’t promise that any dish is free from them.", """
<h2>Check the label every time</h2>
<p>Many recipes contain one or more of the 14 allergens that UK food law highlights: celery, cereals containing gluten, crustaceans, eggs, fish, lupin, milk, molluscs, mustard, peanuts, sesame, soya, sulphites and tree nuts.</p>
<p>Ingredient lists here may be shortened, and brands change what they use. Read the packet, and check the original recipe too. Our recipe pages don’t carry allergen labels.</p>
<h2>Vegetarian and vegan</h2>
<p>Chapters are sorted by the recipe as posted. Some everyday ingredients, such as parmesan, Worcestershire sauce and some wines, may not be suitable. Look for a label that says so.</p>
<h2>Cook it safely</h2>
<ul><li>Cook chicken, turkey, pork, burgers, sausages and kebabs until steaming hot all the way through, with no pink meat and clear juices.</li>
<li>Wash hands, boards and knives after handling raw meat, fish or eggs.</li>
<li>Cool leftovers quickly and put them in the fridge within one to two hours. Take extra care with rice.</li>
<li>Reheat food until it is steaming hot throughout.</li>
<li>Ovens and air fryers vary, so treat times as a guide.</li></ul>
<p>For official advice, see the <a href="https://www.food.gov.uk">Food Standards Agency</a>. If someone has a severe allergic reaction in the UK, call 999.</p>"""),

("security", "Security", "This website has no logins, no payments and no visitor database, so there is nothing of yours here to steal.", f"""
<h2>How it is protected</h2>
<ul><li>Every page is sent over an encrypted HTTPS connection.</li>
<li>The pages are plain files. No visitor information is stored behind them.</li>
<li>Your browser is told to load scripts, fonts and pictures only from this website, so there are no third-party trackers or plug-ins.</li>
<li>When you follow a link to another website, we ask your browser not to tell it which page you came from.</li></ul>
<h2>Watch out for fakes</h2>
<p>This website will never ask for your password, bank details or payment. If a page or message using our name does, don’t reply and don’t enter anything.</p>
<h2>Report a problem</h2>
<p>If you find a security problem, please tell us through the {CONTACT}. No website can promise to be perfectly secure, but we’ll look into it.</p>"""),

("accessibility", "Accessibility", "We want everyone to be able to use this cookbook, on any device.", f"""
<h2>What we’ve done</h2>
<ul><li>Text can be enlarged in your browser, and pages adjust to phones and tablets.</li>
<li>Links, buttons and search can be used with a keyboard.</li>
<li>Pages have clear headings and a link to skip to the content.</li>
<li>Colours follow your device’s light or dark setting.</li>
<li>Recipes can be read without scripts and printed.</li></ul>
<h2>Known limits</h2>
<p>We haven’t had a formal accessibility audit. Some recipes link to videos and posts on other websites, which may not have captions or descriptions.</p>
<h2>Tell us</h2>
<p>If something is hard to use, let us know through the {CONTACT}.</p>"""),

("copyright", "Copyright and credits", "Most of these recipes were created by other cooks. We name them and link to the original wherever we can.", f"""
<h2>Recipes</h2>
<p>We write short versions in our own words, and the credit under each title shows who shared the recipe. Please visit the original to support them.</p>
<h2>Photos</h2>
<p>Food photos show a similar dish. They come from Wikimedia Commons under open licences, or from public-domain collections. Every photographer and licence is on the <a href="credits.html">photo credits</a> page. The photo on our welcome page may not be reused without permission.</p>
<h2>Typeface and icons</h2>
<p>The typeface is Libre Caslon Text, under the SIL Open Font License. Social media logos belong to their owners.</p>
<h2>Is something here yours?</h2>
<p>If you’d like a credit corrected or a recipe or photo removed, use the {CONTACT}. Tell us the page and what you’d like changed, and we’ll look at it as soon as we can.</p>"""),
]
