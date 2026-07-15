const searchInput = document.getElementById('searchInput');
const categoryButtons = document.querySelectorAll('.category-card');
const backButtons = document.querySelectorAll('.back-link');
const themeToggle = document.getElementById('themeToggle');
const comparePanel = document.getElementById('comparePanel');
const closeCompare = document.getElementById('closeCompare');
const compareShortcut = document.getElementById('compareShortcut');
const compareOne = document.getElementById('compareOne');
const compareTwo = document.getElementById('compareTwo');
const comparisonOne = document.getElementById('comparisonOne');
const comparisonTwo = document.getElementById('comparisonTwo');
const introPanel = document.querySelector('.intro-panel');
const fruitData = JSON.parse(document.getElementById('fruitData').textContent);
const vegetableData = JSON.parse(document.getElementById('vegetableData').textContent);
const allItems = [...fruitData, ...vegetableData];

const sections = {
  fruit: document.getElementById('fruitsSection'),
  vegetable: document.getElementById('vegetablesSection'),
};

const listContainers = {
  fruit: document.getElementById('fruitList'),
  vegetable: document.getElementById('vegetableList'),
};

const detailContainers = {
  fruit: document.getElementById('fruitDetails'),
  vegetable: document.getElementById('vegetableDetails'),
};

function truncateText(text, maxLength = 90) {
  if (!text) return '';
  return text.length > maxLength ? `${text.slice(0, maxLength).trimEnd()}…` : text;
}

function renderCards(category, query = '') {
  const items = category === 'fruit' ? fruitData : vegetableData;
  const container = listContainers[category];
  const detailContainer = detailContainers[category];
  container.innerHTML = '';
  detailContainer.innerHTML = '';

  const filteredItems = items.filter((item) => {
    if (!query) return true;
    const haystack = `${item.name} ${item.description} ${item.benefits.join(' ')} ${item.nutrients.map((entry) => entry.name).join(' ')}`.toLowerCase();
    return haystack.includes(query);
  });

  filteredItems.forEach((item) => {
    const card = document.createElement('button');
    card.className = 'item-card';
    card.type = 'button';
    card.dataset.name = item.name.toLowerCase();
    card.dataset.search = `${item.name} ${item.description} ${item.benefits.join(' ')} ${item.nutrients.map((n) => n.name).join(' ')}`.toLowerCase();
    card.innerHTML = `
      <div class="item-title">
        <img class="item-icon" src="${item.icon}" alt="${item.name}" />
        <div>
          <h3>${item.name}</h3>
          <p class="subtle">${item.best_for}</p>
        </div>
      </div>
      <p class="description">${truncateText(item.description)}</p>
    `;
    card.addEventListener('click', () => showDetail(category, item));
    container.appendChild(card);

    const detail = document.createElement('article');
    detail.className = 'detail-card hidden';
    detail.innerHTML = `
      <div class="detail-header">
        <div>
          <h3>${item.name}</h3>
          <p class="subtle">${item.best_for}</p>
        </div>
        <button class="compare-button" type="button" data-compare-item="${item.name}">Compare</button>
      </div>
      <p class="description">${item.description}</p>
      <p class="reference-note">${item.reference}</p>
      <div class="nutrition-list">
        ${item.nutrients.map((entry) => `
          <div class="nutrition-pill">
            <div class="nutrition-circle"><span>${entry.daily_value}</span></div>
            <div>
              <strong>${entry.name}</strong>
              <p>${entry.amount} · ${entry.detail}</p>
            </div>
          </div>
        `).join('')}
      </div>
      <div class="info-block">
        <h4>Why it matters</h4>
        <ul>${item.benefits.map((benefit) => `<li>${benefit}</li>`).join('')}</ul>
      </div>
      <div class="info-block">
        <h4>Potential impact of limited intake</h4>
        <ul>${item.risks.map((risk) => `<li>${risk}</li>`).join('')}</ul>
      </div>
      <div class="season-pill">Best season: ${item.season}</div>
    `;
    detailContainer.appendChild(detail);
  });
}

function showHomeView() {
  if (introPanel) introPanel.classList.remove('hidden');
  Object.values(sections).forEach((section) => section.classList.add('hidden'));
  Object.values(listContainers).forEach((container) => {
    container.innerHTML = '';
  });
  Object.values(detailContainers).forEach((container) => {
    container.innerHTML = '';
  });
}

function showCategory(category, query = '') {
  Object.entries(sections).forEach(([name, section]) => {
    section.classList.toggle('hidden', name !== category);
  });
  if (introPanel) introPanel.classList.add('hidden');
  renderCards(category, query);
}

function getCategoryForQuery(query) {
  const fruitMatches = fruitData.filter((item) => {
    const haystack = `${item.name} ${item.description} ${item.benefits.join(' ')} ${item.nutrients.map((entry) => entry.name).join(' ')}`.toLowerCase();
    return haystack.includes(query);
  });
  const vegetableMatches = vegetableData.filter((item) => {
    const haystack = `${item.name} ${item.description} ${item.benefits.join(' ')} ${item.nutrients.map((entry) => entry.name).join(' ')}`.toLowerCase();
    return haystack.includes(query);
  });

  if (fruitMatches.length && !vegetableMatches.length) return 'fruit';
  if (vegetableMatches.length && !fruitMatches.length) return 'vegetable';
  if (fruitMatches.length && vegetableMatches.length) return 'fruit';
  return null;
}

function showDetail(category, item) {
  const detailContainer = detailContainers[category];
  const details = Array.from(detailContainer.children);
  const cards = Array.from(listContainers[category].children);
  details.forEach((detail) => detail.classList.add('hidden'));
  cards.forEach((card) => card.classList.remove('active'));

  const target = details.find((detail) => detail.querySelector('h3')?.textContent === item.name);
  const activeCard = cards.find((card) => card.dataset.name === item.name.toLowerCase());

  if (target) {
    target.classList.remove('hidden');
    target.scrollIntoView({ behavior: 'smooth', block: 'start', inline: 'nearest' });
  }
  if (activeCard) {
    activeCard.classList.add('active');
    activeCard.scrollIntoView({ behavior: 'smooth', block: 'center', inline: 'nearest' });
  }
}

function applySearch() {
  const query = searchInput.value.toLowerCase().trim();
  if (!query) {
    showHomeView();
    return;
  }

  const category = getCategoryForQuery(query);
  if (category) {
    showCategory(category, query);
    return;
  }

  showHomeView();
}

categoryButtons.forEach((button) => {
  button.addEventListener('click', () => showCategory(button.dataset.category));
});

backButtons.forEach((button) => {
  button.addEventListener('click', () => {
    searchInput.value = '';
    showHomeView();
  });
});

searchInput.addEventListener('input', applySearch);

function setTheme(mode) {
  document.body.classList.toggle('dark', mode === 'dark');
  themeToggle.textContent = mode === 'dark' ? '☀️ Light mode' : '🌙 Dark mode';
}

themeToggle?.addEventListener('click', () => {
  const isDark = document.body.classList.toggle('dark');
  setTheme(isDark ? 'dark' : 'light');
});

closeCompare?.addEventListener('click', () => {
  comparePanel.classList.add('hidden');
});

function renderComparison() {
  const firstName = compareOne.value;
  const secondName = compareTwo.value;
  const allItems = [...fruitData, ...vegetableData];
  const firstItem = allItems.find((item) => item.name === firstName);
  const secondItem = allItems.find((item) => item.name === secondName);

  if (!firstItem || !secondItem) return;

  const createMarkup = (item) => `
    <div class="item-title">
      <img class="item-icon" src="${item.icon}" alt="${item.name}" />
      <div>
        <h3>${item.name}</h3>
        <p class="subtle">${item.best_for}</p>
      </div>
    </div>
    <p class="description">${item.description}</p>
    <p class="reference-note">${item.reference}</p>
    <div class="nutrition-list">
      ${item.nutrients.map((entry) => `
        <div class="nutrition-pill">
          <div class="nutrition-circle"><span>${entry.daily_value}</span></div>
          <div>
            <strong>${entry.name}</strong>
            <p>${entry.amount} · ${entry.detail}</p>
          </div>
        </div>
      `).join('')}
    </div>
    <div class="info-block">
      <h4>Why it matters</h4>
      <ul>${item.benefits.map((benefit) => `<li>${benefit}</li>`).join('')}</ul>
    </div>
    <div class="season-pill">Best season: ${item.season}</div>
  `;

  comparisonOne.innerHTML = createMarkup(firstItem);
  comparisonTwo.innerHTML = createMarkup(secondItem);
}

compareShortcut?.addEventListener('click', () => {
  comparePanel.classList.remove('hidden');
  renderComparison();
});

compareOne?.addEventListener('change', () => {
  comparePanel.classList.remove('hidden');
  renderComparison();
});
compareTwo?.addEventListener('change', () => {
  comparePanel.classList.remove('hidden');
  renderComparison();
});

document.addEventListener('click', (event) => {
  const compareButton = event.target.closest('[data-compare-item]');
  if (compareButton) {
    const chosenValue = compareButton.dataset.compareItem;
    comparePanel.classList.remove('hidden');
    compareOne.value = chosenValue;
    if (compareTwo.value === chosenValue) {
      compareTwo.value = compareOne.options[1]?.value || compareTwo.value;
    }
    renderComparison();
  }
});

renderComparison();
setTheme('light');
