import { routes, href, icon, photo, next, gallery, link } from './components.mjs'
import { rides, celebration, personal, leadership, leaves } from './media.js'
import { career, oilfield, habits, technology } from './stories.mjs'

// Enable only after the CV-listed destination has been verified for release.
export const profile = process.env.LINKEDIN_VERIFIED === 'true' ?
  `<a class="cta" href="https://www.linkedin.com/in/mouniraswad" rel="noreferrer">
    <svg aria-hidden="true" viewBox="0 0 24 24" fill="currentColor">
      <circle cx="4" cy="4" r="2.4"/><path d="M2 9h4v13H2zm7 0h4v1.8c2-3.9 9-3.2 9 3V22h-4v-7c0-3.6-5-3.6-5 0v7H9z"/>
    </svg>Mounir Aswad on LinkedIn</a>` : ''

function intro(section, heading, lead, image = '', parent = 'home') {
  return `<div class="page-intro ${image ? 'split' : ''}"><div>
    <a class="back" href="${href(parent)}">${icon('arrow-left')} ${routes[parent][1]}</a>
    ${section ? `<p class="eyebrow">${section}</p>` : ''}
    <h1>${heading}</h1><p class="lead">${lead}</p>
  </div>${image}</div>`
}

function practice() {
  return `<section class="practice js" aria-labelledby="practice-heading">
    ${photo(leaves, '', '(max-width: 760px) 100vw, 1100px')}
    <div class="panel">
      <h2 id="practice-heading">Practice timer</h2>
      <div class="clock">
        <div role="timer" aria-label="Time remaining">20:00</div>
        <span role="status">Ready</span>
      </div>
      <form id="duration">
        <label for="minutes">Minutes</label>
        <input id="minutes" type="number" min="1" max="180" value="20" required>
        <button class="cta" id="toggle">Start</button>
        <button type="button" id="reset">Reset</button>
      </form>
      <label><input type="checkbox" id="motion"> Gentle animation</label>
      <small id="reduced" hidden>Animation is off while your device prefers reduced motion.</small>
      <label><input type="checkbox" id="count"> Count breaths</label>
      <div id="counter" hidden>
        <div><button id="minus" aria-label="Previous breath">${icon('minus')}</button>
          <output aria-label="Set and breath">1-1</output>
          <button id="plus" aria-label="Next breath">${icon('plus')}</button></div>
        <form id="correct">
          <label>Set <input id="set" type="number" min="1" max="9999" value="1" required></label>
          <label>Breath <input id="breath" type="number" min="1" max="10" value="1" required></label>
          <button>Update count</button>
        </form>
      </div>
    </div>
  </section>`
}

export function pages() {
  return {
    about: `${intro('About Me', 'I’m Mounir Aswad.',
      'I live in Canada. My work has taken me from oilfields to software and telecommunications. The question I keep coming back to is how to make good use of the time I have.',
      photo(personal, 'Mounir seated by a sunny window', undefined, true))}
      <article>
        <h2>What I make time for</h2>
        <p>When I worked as a field engineer, the people beside me depended on my judgment. Years later, writing software, I found myself thinking about people I might never meet. How long would they have to wait for a program to start, and how often would they have to do it?</p>
        <p>Today, what I enjoy about leading a team is seeing someone learn to solve a problem in their own way. I’m still learning, too. Patience takes practice, especially when I’m convinced I already know the answer.</p>
        <h2>Beyond work</h2>
        <p>On a long ${link('cycling', 'bike ride')}, my attention comes back to the road, the sky and the friends riding with me. In ${link('meditation', 'meditation')}, I practice bringing it back to a single breath.</p>
        <p>Some of the most rewarding time I’ve spent in my ${link('community', 'community')} has been outdoors, helping people grow food together in Mississauga.</p>
        ${next('career', 'Follow my professional journey')}
      </article>`,
    career: career(intro, profile),
    oil: oilfield(intro),
    leadership: `${intro('Leadership', 'Setting a direction together',
      'Management keeps the work running today. Leadership asks where we want to go and gives people a reason to help us get there.',
      `<figure>${photo(leadership, 'Illustration of a group walking side by side toward sunrise', undefined, true)}
      <figcaption>A shared journey · Conceptual illustration</figcaption></figure>`)}
      <article>
        <h2>Before I judge a mistake</h2>
        <p>Imagine two people spilling a glass of water. One knocked it over reaching for something. The other tipped it over in anger. The water needs cleaning up either way, but I’d have two very different conversations.</p>
        <p>At work I want to understand what someone intended, what they knew and whether this has happened before. Then we can talk honestly about the impact, what needs fixing and what they’ll do differently. People need to know they can bring me a problem early.</p>
        <h2>Character in daily decisions</h2>
        <p>For me, integrity includes the courage to tell the truth when I’ve made the mistake. My attitude in that moment says a great deal about whether it’s safe for someone else to do the same. Compassion and accountability both belong in that conversation.</p>
        <h2>What stays with me from Covey</h2>
        <p>Stephen R. Covey’s <em>The 7 Habits of Highly Effective People</em> has shaped how I set priorities. I return most often to the second habit. If I can picture a good outcome clearly, it gets much easier to decide what deserves my attention today.</p>
        ${next('habits', 'How I practice the Seven Habits')}
      </article>`,
    habits: habits(intro),
    tech: technology(intro),
    cycling: `${intro('Cycling &amp; Fitness', 'The Road to Freedom',
      'Some days I ride close to home. On longer rides, the road can take me from Mississauga to Niagara Falls. What I remember most is the feeling of having the whole sky ahead of me.',
      photo(rides[0][0], rides[0][2], undefined, true))}
      <h2>Along the way</h2>
      <p class="lead">The day’s routines fall away as I settle into the ride. A stop by the water or a few minutes talking with a friend can be the part I look forward to most.</p>
      ${gallery(rides)}`,
    community: `${intro('Community', 'Finding ways to contribute',
      'I care about how we treat each other, the animals around us and the places we share. Volunteering gives me a way to put that care into practice.',
      photo(celebration[0][0], celebration[0][2], undefined, true))}
      <article>
        <h2>Growing food in Mississauga</h2>
        <p>I helped with a community organic garden in Mississauga, working with local parks representatives. That garden and my involvement with EcoSource gave me a way to connect with neighbours through a shared interest in the environment.</p>
        <h2>My Syrian community</h2>
        <p>Raising awareness about Syria, taking part in civic life and supporting community initiatives matter to me. So does the simple pleasure of gathering in one room to celebrate together.</p>
      </article>
      ${gallery(celebration)}`,
    meditation: `${intro('Meditation &amp; Personal Growth', 'The Journey Within',
      'Over decades of exploring meditation, I’ve kept coming back to one simple practice inspired by Zen. I sit quietly and follow my breath.')}
      ${practice()}
      <article><h2>How I count</h2>
        <p>I give each breath two numbers. The first marks the set and the second marks the breath. I count <strong>1-1, 1-2</strong> and so on through <strong>1-10</strong>. The next breath is <strong>2-1</strong>. After <strong>2-10</strong>, I move to <strong>3-1</strong>.</p>
        <p>When my attention wanders, I notice it, estimate where I left off and pick up there. That moment of noticing is part of the practice. Over time it helps me pause before reacting in everyday life.</p>
        <h2>At your own pace</h2>
        <p>I like to sit for 20 minutes. Choose a length that works for you and breathe naturally. The timer is silent. You can leave the screen alone, turn on a gentle visual rhythm or use the optional counter. Use the minus and plus buttons to go back or forward, or enter a set and breath to pick up anywhere.</p>
      </article>`,
    contact: `${intro('', 'Contact', profile ? 'You can reach me through my professional profile.' :
      'Public contact details will be added here once confirmed.')}<article>${profile || next('about', 'More about me')}</article>`,
    privacy: `${intro('', 'Privacy', 'You can browse this portfolio and use the meditation timer without an account.')}
      <article><h2>Your homepage choice</h2>
        <p>When you select Professional or Personal, this site saves that choice in your browser’s local storage under <code>homepage-style</code>. It stays on this device until you change it or clear site data. If storage is blocked, you can still switch layouts for the current page.</p>
        <h2>Search and meditation</h2>
        <p>Search runs in this page. The timer, animation and breath count also run in your browser. The site does not save searches or session details or send them to a server.</p>
        <h2>Page requests</h2>
        <p>The site loads its fonts, photos and video from its own host. Its code sets no cookies and includes no analytics or advertising scripts. The hosting provider receives standard web requests, including your IP address and the files requested.</p>
        ${profile ? '<p>If you follow the LinkedIn link, LinkedIn’s privacy policy applies there.</p>' : ''}
      </article>`
  }
}
