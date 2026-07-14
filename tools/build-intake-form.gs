/**
 * build-intake-form.gs — builds the AI Coaching intake form in Google Forms.
 *
 * This is the form specified in planning/intake-form-plan.md: 21 fields, five
 * titled sections, one page. Running it creates the form AND a linked response
 * spreadsheet, then logs the links you need.
 *
 * HOW TO RUN (about two minutes, once):
 *   1. Go to script.google.com and create a new project.
 *   2. Paste this whole file over the contents of Code.gs.
 *   3. Run `buildIntakeForm`. Google will ask you to authorize it — that is the
 *      script asking for permission to create a form and a sheet in YOUR Drive.
 *   4. Open the Execution log. It prints the edit link, the live link, and the
 *      iframe snippet for the Wix page.
 *
 * Re-running it makes a SECOND form; it does not update the first. To change the
 * form after it exists, either edit it in the Forms UI or delete it and re-run.
 *
 * Four things this script CANNOT do — Apps Script has no API for them, so they
 * are done by hand in the Forms UI afterwards (see planning/intake-form-runbook.md):
 *   - upload the header banner
 *   - set the theme colour to navy #000B29
 *   - set the fonts
 *   - publish / set link sharing
 */

var FORM_TITLE = 'AI Coaching Intake';
var SHEET_TITLE = 'AI Coaching Intake — Responses';

var FORM_DESCRIPTION =
  "Two minutes, mostly clicks. This lets me tailor your first session instead of " +
  "spending it on discovery.";

var CONFIRMATION =
  "Thanks — I'll have your starter material out shortly, and I'll come to our first " +
  "session having already read this.";

var PRIVACY_NOTE =
  "I use this only to prepare your sessions. I won't share it, and nothing identifying " +
  "you goes into any write-up without asking you first.";

function buildIntakeForm() {
  var form = FormApp.create(FORM_TITLE)
    .setDescription(FORM_DESCRIPTION)
    .setConfirmationMessage(CONFIRMATION)
    .setCollectEmail(false)          // email is a field; sign-in is friction
    .setRequireLogin(false)
    .setAllowResponseEdits(false)
    .setLimitOneResponsePerUser(false)
    .setShowLinkToRespondAgain(false)
    .setProgressBar(false);          // one page, so a progress bar says nothing

  sectionA(form);
  sectionB(form);
  sectionC(form);
  sectionD(form);
  sectionE(form);

  form.addSectionHeaderItem()
    .setTitle('Privacy')
    .setHelpText(PRIVACY_NOTE);

  var sheet = SpreadsheetApp.create(SHEET_TITLE);
  form.setDestination(FormApp.DestinationType.SPREADSHEET, sheet.getId());

  report(form, sheet);
}

/* ---------- Section A — Who you are ---------- */

function sectionA(form) {
  form.addSectionHeaderItem()
    .setTitle('A. Who you are');

  form.addTextItem().setTitle('First name').setRequired(true);
  form.addTextItem().setTitle('Last name').setRequired(true);

  form.addTextItem()
    .setTitle('Email')
    .setRequired(true)
    .setValidation(FormApp.createTextValidation().requireTextIsEmail().build());

  // The optional fields each carry their own reason for existing. People wonder
  // why you want a phone number unless you tell them.
  form.addTextItem()
    .setTitle('Phone')
    .setHelpText("Optional — only if you'd rather I text you about scheduling.")
    .setRequired(false);

  form.addTextItem()
    .setTitle('LinkedIn profile')
    .setHelpText('Optional — saves you explaining your background to me.')
    .setRequired(false);

  form.addTextItem()
    .setTitle('GitHub profile')
    .setHelpText('Optional — only if you have one.')
    .setRequired(false);
}

/* ---------- Section B — Your work ---------- */

function sectionB(form) {
  form.addSectionHeaderItem()
    .setTitle('B. Your work');

  form.addTextItem()
    .setTitle('Company or organization')
    .setHelpText('Optional — "self-employed" or "none" is a fine answer.')
    .setRequired(false);

  form.addMultipleChoiceItem()
    .setTitle('What industry are you in?')
    .setChoiceValues([
      'Software / Tech',
      'Finance, Banking, or Insurance',
      'Healthcare or Medical',
      'Legal',
      'Education',
      'Real Estate',
      'Construction, Trades, or Manufacturing',
      'Marketing, Advertising, or Media',
      'Retail or E-commerce',
      'Professional Services / Consulting',
      'Nonprofit or Government'
    ])
    .showOtherOption(true)
    .setRequired(true);

  form.addTextItem()
    .setTitle("What's your job title?")
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('Which best describes what you actually do day to day?')
    .setChoiceValues([
      'I write code or build software (engineer, developer, data)',
      'I manage projects, programs, or people',
      'I run the business (owner, founder, executive)',
      'I sell, market, or work directly with clients',
      'I do operations, admin, finance, or HR',
      'I do design or creative work',
      'I teach, train, or work in education',
      'I do research or analysis'
    ])
    .showOtherOption(true)
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle("Roughly how many hours a week go to repetitive work you'd hand off if you could?")
    .setChoiceValues([
      'Under 2',
      '2–5',
      '5–10',
      '10+',
      'Honestly, most of my week'
    ])
    .setRequired(true);
}

/* ---------- Section C — Your AI today ---------- */

function sectionC(form) {
  form.addSectionHeaderItem()
    .setTitle('C. Your AI today')
    .setHelpText('No wrong answers here — this is how I pitch your first session at the right level.');

  form.addCheckboxItem()
    .setTitle('Which AI tools have you actually used?')
    .setChoiceValues([
      'ChatGPT',
      'Claude',
      'Gemini',
      'Microsoft Copilot',
      'GitHub Copilot, Cursor, or another AI coding tool',
      'Perplexity',
      'Image tools (Midjourney, DALL·E, etc.)',
      'NotebookLM',
      'AI built into an app I already use (Notion, Slack, Salesforce, etc.)',
      'None yet'
    ])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('In a typical work week, how often do you use AI?')
    .setChoiceValues([
      'Never',
      'A few times a month',
      'A few times a week',
      'Most days',
      "Many times a day — it's part of my workflow"
    ])
    .setRequired(true);

  // The ability tier. The single most valuable question on the form: an ordered
  // ladder, answered behaviourally rather than by self-rating.
  form.addMultipleChoiceItem()
    .setTitle("What's the most advanced thing you've done with AI?")
    .setHelpText('Pick the highest one that applies.')
    .setChoiceValues([
      'Nothing yet',
      'Asked it questions, or had it write or rewrite text',
      'Gave it my own documents or data and had it work with them',
      'Set up something reusable — a saved prompt, a custom GPT, a project, a template',
      'Automated a multi-step workflow, or connected AI to other tools',
      'Used an API, coded with an AI agent, or built an app'
    ])
    .setRequired(true);

  form.addScaleItem()
    .setTitle('How would you rate your AI confidence today?')
    .setBounds(1, 5)
    .setLabels('Total beginner', 'I teach other people')
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('Do you write code, or work heavily with spreadsheets and data?')
    .setChoiceValues([
      'I code regularly',
      'I code a little, or I used to',
      "No code, but I'm strong with spreadsheets or data",
      'Neither, really'
    ])
    .setRequired(true);
}

/* ---------- Section D — What you can actually use ---------- */

function sectionD(form) {
  form.addSectionHeaderItem()
    .setTitle('D. What you can actually use')
    .setHelpText("So I don't spend our first session teaching you a tool your IT department blocks.");

  form.addMultipleChoiceItem()
    .setTitle('At work, are you free to use AI tools like ChatGPT or Claude?')
    .setChoiceValues([
      'Yes, freely',
      'Yes, but only company-approved tools',
      'Not sure',
      'No — restricted or blocked',
      "N/A, I'm my own boss"
    ])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('Do you regularly handle confidential or regulated information?')
    .setChoiceValues([
      'No',
      'Yes — client or customer data',
      'Yes — student or education records',
      'Yes — regulated data (health, financial, or legal)',
      'Not sure'
    ])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('What computer will you be on during our sessions?')
    .setChoiceValues([
      'Windows',
      'Mac',
      'Chromebook or mostly browser-based',
      'iPad or tablet',
      'Not sure'
    ])
    .setRequired(true);
}

/* ---------- Section E — What you want out of this ---------- */

function sectionE(form) {
  form.addSectionHeaderItem()
    .setTitle('E. What you want out of this');

  form.addCheckboxItem()
    .setTitle('What would make these sessions a clear win for you?')
    .setHelpText('Pick up to 3.')
    .setChoiceValues([
      'Save time on repetitive tasks',
      'Write or edit faster',
      'Analyze documents or data',
      'Automate a workflow',
      'Build something (an app, a tool, a script)',
      'Get genuinely good at prompting',
      "Keep up — I don't want to fall behind",
      'Use AI better with my team'
    ])
    .showOtherOption(true)
    .setValidation(FormApp.createCheckboxValidation().requireSelectAtMost(3).build())
    .setRequired(true);

  form.addParagraphTextItem()
    .setTitle('Anything specific you want to point AI at?')
    .setHelpText(
      "Optional. An AI tool you're curious about, a project you're working on, a workflow " +
      'that drives you crazy — the more specific you are, the more your first session is ' +
      'about your actual work. One sentence is plenty.')
    .setRequired(false);
}

/* ---------- Output ---------- */

function report(form, sheet) {
  var live = form.getPublishedUrl();
  var embedSrc = live.replace('/viewform', '/viewform?embedded=true');

  Logger.log('');
  Logger.log('=== AI Coaching Intake — built ===');
  Logger.log('Edit the form:   %s', form.getEditUrl());
  Logger.log('Live link:       %s', live);
  Logger.log('Responses sheet: %s', sheet.getUrl());
  Logger.log('');
  Logger.log('Iframe src for the Wix page:');
  Logger.log('%s', embedSrc);
  Logger.log('');
  Logger.log('Still to do by hand in the Forms UI — see planning/intake-form-runbook.md:');
  Logger.log('  1. Upload assets/images/wolfpack-intake-header.png as the header image.');
  Logger.log('  2. DECLINE the theme colour Forms offers (it samples the coral). Set navy #000B29 by hand.');
  Logger.log('  3. Header font Roboto; question/body font Montserrat, or Roboto if it is not offered.');
  Logger.log('  4. Publish the form and set it to anyone with the link.');
}
