import { href, icon, photo, next, link } from './components.mjs'
import { professional, oil, clip } from './media.js'

const jobs = [
  ['1991–1995', 'Senior Wireline Field Engineer', 'Schlumberger Wireline &amp; Testing',
    'On international assignments I supervised field crews, prepared equipment and trained people in technical work and safety.'],
  ['1997–2000', 'Application Developer / Systems Consultant', 'Enterprise software',
    'I moved into software, working on credit processing, automated approvals, pricing and database migrations.'],
  ['2000–August 2009', 'Systems Specialist, Development &amp; Integration', 'Allstream / Zayo',
    'I built billing applications and reusable tools, worked on database migrations and helped applications start faster.'],
  ['August 2009–February 2015', 'Team Lead, Custom Solutions – IT / Solution Architect', 'Allstream / Zayo',
    'I brought teams together to turn complex requests into designs and estimates. From June 2011 to January 2012 I also led two Internet and Voice Billing teams in an acting role.'],
  ['February 2015–November 2016', 'Carrier Relations Manager', 'Allstream / Zayo',
    'I managed carrier relationships, looked after purchase orders and contract workflows, and used scorecards to compare cost and service quality.'],
  ['Beginning November 2016', 'Manager, Access Management, Disconnects &amp; Telco Audit', 'Allstream / Zayo',
    'My focus shifted to coaching teams responsible for carrier disconnects and expense audits. I worked with Finance, Sales and Service Delivery to improve billing controls and make handoffs more consistent.']
]

export function career(intro, profile) {
  return `${intro('Work', 'Professional Journey',
    'I began in international field engineering. In Canada, I moved into software and telecom, then into leading the teams responsible for day-to-day operations.',
    `<div class="headshot">${photo(professional, 'Mounir Aswad in a grey suit', '280px', true)}</div>`)}
    <ol class="timeline">${jobs.map(([dates, role, organization, description], i) => `
      <li><p class="date">${dates}</p><h2>${role}</h2><strong>${organization}</strong>
        <p>${description}</p>
        ${i === 0 ? `<a class="oil-card" href="${href('oil')}">
          ${photo(oil, 'Two men standing beside oilfield equipment', '280px')}
          <span>My Oilfield Engineering Years ${icon('arrow-right')}</span></a>` : ''}
      </li>`).join('')}
    </ol>
    <article><h2>Education and training</h2>
      <p>I earned a Bachelor of Science in Computer Science from the State University of New York, Empire State College. My professional development has included software development, project management, Six Sigma and leadership training.</p>
      ${profile || next('leadership')}
    </article>`
}

export function oilfield(intro) {
  return `${intro('Schlumberger Wireline &amp; Testing · 1991–1995', 'My Oilfield Engineering Years',
    'As a wireline field engineer on international assignments, I learned early how closely technical judgment and responsibility for people are connected.',
    `<figure>${photo(oil, 'Two men standing beside oilfield equipment', undefined, true)}
      <figcaption>Beside the field equipment · Personal archive</figcaption></figure>`, 'career')}
    <article>
      <h2>Taking responsibility in the field</h2>
      <p>I supervised crews and wireline logging work. I had to know whether our equipment was ready and make sure the crew had the technical and safety training the job required. Learning to explain what mattered to someone else was a good test of how well I understood it myself.</p>
      <h2>A lesson from a cement-bond log</h2>
      <p>During a cement-bond-log assignment, someone offered a suggestion about the work. What stayed with me was the weight of deciding what to do with that advice.</p>
      <p>I owed the person a fair hearing. I also owed the crew my own reading of the evidence. Even when I trusted the person offering an opinion, the judgment was still mine to make. I’ve carried that lesson into every team I’ve led since.</p>
      <h2>From the archive</h2>
      <figure><video controls playsinline preload="none" width="882" height="720" aria-describedby="montage">
        <source src="/media/${clip}" type="video/mp4">
        <a href="/media/${clip}">Open the silent montage</a>
      </video><figcaption id="montage">A recent, silent eight-second montage of archival photographs showing a Schlumberger vehicle and the Euphrates Dam, with the original Arabic captions.</figcaption></figure>
      ${next('career', 'Return to my career timeline')}
    </article>`
}

const lessons = [
  ['Choose my response', 'When a delivery slips, I can spend the morning assigning blame. I’d rather use the first call to find out what I can do to unblock the work.'],
  ['Begin with the end in mind', 'This is the habit I return to most. Before asking for a report, I picture the person reading it. What decision should they be able to make? Sometimes the answer changes the entire request.'],
  ['Protect time for priorities', 'A coaching conversation is easy to put off because it rarely feels urgent. If helping someone grow is a priority, I want to see that time on my calendar.'],
  ['Look for a fair outcome', 'When two teams need the same resource, I ask which deadlines are fixed and why. A different sequence can protect what matters to both teams.'],
  ['Listen for understanding', 'Before I offer a solution, I try to describe the problem in the other person’s words. If they correct me, I’ve learned something useful before committing to a direction.'],
  ['Build on different strengths', 'Someone who performs a task every day can spot an exception a developer might miss. I want the two of them at the same table while the design is still easy to change.'],
  ['Make room for renewal', 'I have to choose how to divide my time between work, learning, community and rest. A ride outside and a few quiet minutes help me bring more patience to the next conversation.']
]

export function habits(intro) {
  return `${intro('Leadership', 'The Seven Habits',
    'These are my own reflections on Stephen R. Covey’s The 7 Habits of Highly Effective People, with examples of how I try to put each idea to work.', '', 'leadership')}
    <article><ol class="lessons">${lessons.map(([title, body]) => `
      <li><h2>${title}</h2><p>${body}</p></li>`).join('')}</ol>
      ${next('leadership', 'Back to leadership')}</article>`
}

const cases = [
  ['laptop', 'Software Innovation', 'Waiting for an application to start',
    'Every launch of a slow application asks someone to wait. As a developer, I kept asking whether we could change the way it started. I took that idea through the review process and helped improve startup performance.',
    'A delay that looks small in a test can matter a great deal to the person living with it every day.'],
  ['workflow', 'Business Automation', 'Following a service through to the final bill',
    'A disconnected telecom service can still appear on an invoice. In operations, I worked with teams to standardize handoffs and reconcile carrier charges against service changes. Clearer records made discrepancies easier to investigate.',
    'Before automating a check, agree on what counts as complete and who will look after the exceptions.'],
  ['chart-no-axes-combined', 'Artificial Intelligence', 'Learning to build a useful report',
    'When I wanted to learn a new reporting technique, I used AI to explore how to build a visual. One way to practice is to make up a small set of numbers, try two different charts and check each result by hand.',
    'I learn more when I can explain why a chart works and spot where it might mislead someone.']
]

export function technology(intro) {
  return `${intro('Technology &amp; Projects', 'Technology should give people their time back.',
    'Before I choose a tool, I ask whose day will change and what they’ll be able to do with the time they save.')}
    <div class="cases">${cases.map(([symbol, title, problem, story, lesson]) => `
      <section>${icon(symbol)}<h2>${title}</h2><h3>${problem}</h3>
        <p>${story}</p><p class="lesson">${lesson}</p></section>`).join('')}</div>
    <section><h2>My Digital Projects</h2>
      <div class="projects">
        <div><h3>Daily Hub</h3><p>Illustrative day plan · Fictional data</p>
          <ul><li>08:00 &nbsp; Morning ride</li><li>10:30 &nbsp; Study a new reporting tool</li><li>16:00 &nbsp; Garden volunteer shift</li></ul></div>
        <div><h3>FreeSyrians.ca</h3><p>Community project · Preview pending</p></div>
        <div><h3>Abir.ca</h3><p>Personal project · Preview pending</p></div>
        <div><h3>Mounir.ca</h3><p>This portfolio brings my work and interests together. Try both ${link('home', 'homepage designs')} or sit with the ${link('meditation', 'meditation timer')}.</p></div>
      </div>
    </section>`
}
