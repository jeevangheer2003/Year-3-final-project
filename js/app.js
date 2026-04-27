/**
 * app.js — Core data loading and shared utilities
 * Loads all JSON data files and exposes them globally via the App object.
 * Every page calls App.init() first to get the data before doing anything else.
 */

// IIFE so none of the internal variables leak into global scope
const App = (() => {
  // Cached data - loaded once and reused across all function calls
  let _researchers = null;
  let _network = null;
  let _topicsCurated = null;
  let _departments = null;

  // Generic fetch wrapper - throws a readable error if the file can't be loaded
  async function loadJSON(path) {
    const resp = await fetch(path);
    if (!resp.ok) throw new Error(`Failed to load ${path}: ${resp.status}`);
    return resp.json();
  }

  // Load all data files in parallel (faster than loading one by one)
  async function init() {
    [_researchers, _network, _topicsCurated, _departments] = await Promise.all([
      loadJSON('data/researchers.json'),
      loadJSON('data/network.json'),
      loadJSON('data/topics_curated.json'),
      loadJSON('data/departments.json'),
    ]);
    return { researchers: _researchers, network: _network, topicsCurated: _topicsCurated, departments: _departments };
  }

  // Simple getters in case other modules need the raw data after init
  function getResearchers()    { return _researchers; }
  function getNetwork()        { return _network; }
  function getTopicsCurated()  { return _topicsCurated; }
  function getDepartments()    { return _departments; }

  // Look up a single researcher by their URL slug
  function getResearcher(slug) {
    return _researchers ? _researchers.find(r => r.slug === slug) : null;
  }

  // Returns the CSS class for department colouring (used on cards and network nodes)
  function deptClass(dept) {
    return dept.includes('AI') || dept.includes('Robotics') ? 'dept-ai' : 'dept-sec';
  }

  // Get 1-2 initials from a name for avatar placeholders
  function initials(name) {
    return name.split(' ').slice(0, 2).map(w => w[0]).join('').toUpperCase();
  }

  // Returns either an <img> with the researcher's photo or a placeholder <div> with initials
  function avatarEl(researcher, size = 'sm') {
    const px = size === 'lg' ? 120 : 56;
    if (researcher.photo_url) {
      const img = document.createElement('img');
      img.src = researcher.photo_url;
      img.alt = researcher.name;
      img.className = size === 'lg' ? 'profile-photo' : 'avatar';
      img.width = px;
      img.height = px;
      // If the photo 404s (happens with some Aston portal images) fall back to initials
      img.onerror = function() {
        const ph = placeholderEl(researcher, size);
        this.replaceWith(ph);
      };
      return img;
    }
    return placeholderEl(researcher, size);
  }

  // Coloured circle with initials - used when no photo is available
  function placeholderEl(researcher, size) {
    const div = document.createElement('div');
    div.className = size === 'lg' ? 'profile-photo-placeholder' : 'avatar-placeholder';
    div.textContent = initials(researcher.name || '?');
    return div;
  }

  // Build a researcher card element for use in the grid views
  function buildResearcherCard(r) {
    const card = document.createElement('div');
    card.className = `researcher-card ${deptClass(r.department)}`;
    card.setAttribute('data-slug', r.slug);

    // Coloured top bar that indicates which department the researcher is in
    const deptBar = document.createElement('div');
    deptBar.className = 'card-dept-bar';
    card.appendChild(deptBar);

    const body = document.createElement('div');
    body.className = 'card-body';

    // Top row: avatar + name/role/department
    const top = document.createElement('div');
    top.className = 'card-top';
    top.appendChild(avatarEl(r));

    const info = document.createElement('div');
    const name = document.createElement('div');
    name.className = 'card-name';
    // Include honorific if present (e.g. "Professor", "Dr")
    name.textContent = (r.honorific ? r.honorific + ' ' : '') + r.name;

    const role = document.createElement('div');
    role.className = 'card-role';
    role.textContent = r.role || '';

    const dept = document.createElement('div');
    dept.className = 'card-dept';
    dept.textContent = r.department;

    info.appendChild(name);
    info.appendChild(role);
    info.appendChild(dept);
    top.appendChild(info);
    body.appendChild(top);

    // Show curated CS topic tags - clicking one goes to that topic on the topics page
    if (r.cs_topics && r.cs_topics.length > 0) {
      const tags = document.createElement('div');
      tags.className = 'keyword-tags';
      r.cs_topics.forEach(topic => {
        const tag = document.createElement('span');
        tag.className = 'keyword-tag';
        tag.textContent = topic;
        // stopPropagation so clicking a tag doesn't also open the profile
        tag.addEventListener('click', e => {
          e.stopPropagation();
          window.location.href = `topics.html?topic=${encodeURIComponent(topic)}`;
        });
        tags.appendChild(tag);
      });
      body.appendChild(tags);
    }

    // Publication count at the bottom of the card
    if (r.total_publications > 0) {
      const pubs = document.createElement('div');
      pubs.className = 'pub-count';
      pubs.textContent = `${r.total_publications} publication${r.total_publications !== 1 ? 's' : ''} (preview)`;
      body.appendChild(pubs);
    }

    card.appendChild(body);
    // Clicking anywhere on the card navigates to the researcher's profile page
    card.addEventListener('click', () => {
      window.location.href = `researcher.html?slug=${r.slug}`;
    });

    return card;
  }

  // Read a single query string parameter from the URL
  function getParam(name) {
    return new URLSearchParams(window.location.search).get(name);
  }

  // Marks the correct nav link as active based on the current page filename
  function setActiveNav() {
    const page = window.location.pathname.split('/').pop() || 'index.html';
    document.querySelectorAll('.nav-links a').forEach(a => {
      const href = a.getAttribute('href');
      if (href === page || (page === '' && href === 'index.html')) {
        a.classList.add('active');
      }
    });
    // Wire up the hamburger toggle for mobile navigation
    const hamburger = document.querySelector('.nav-hamburger');
    const navLinks = document.querySelector('.nav-links');
    if (hamburger && navLinks) {
      hamburger.addEventListener('click', () => {
        navLinks.classList.toggle('open');
      });
      // Close the menu if the user clicks a nav link (navigates away)
      navLinks.querySelectorAll('a').forEach(a => {
        a.addEventListener('click', () => navLinks.classList.remove('open'));
      });
    }
  }

  // Only expose what other scripts actually need
  return { init, getResearchers, getNetwork, getTopicsCurated, getDepartments, getResearcher,
           deptClass, initials, avatarEl, buildResearcherCard, getParam, setActiveNav };
})();
