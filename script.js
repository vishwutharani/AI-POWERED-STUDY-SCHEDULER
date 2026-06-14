// Theme toggle
const themeToggle = document.getElementById('theme-toggle');
themeToggle.addEventListener('click', ()=>{
  document.body.classList.toggle('dark-mode');
  themeToggle.innerText = document.body.classList.contains('dark-mode') ? '☀️' : '🌙';
});

// Quote popup
const quotes = [
  "The journey of a thousand miles begins with one step.",
  "Practice makes perfect.",
  "Don’t watch the clock; do what it does. Keep going.",
  "Your limitation—it’s only your imagination.",
  "Push yourself, because no one else is going to do it for you."
];

function showQuote(){
  const popup = document.getElementById('quote-popup');
  const randomQuote = quotes[Math.floor(Math.random()*quotes.length)];
  popup.textContent=randomQuote;
  popup.classList.add('show');
  setTimeout(()=>popup.classList.remove('show'),8000);
}

window.addEventListener('load', showQuote);
setInterval(showQuote, 10*60*1000);

// Card navigation (example: redirect to respective pages)
document.querySelectorAll('.card').forEach((card,i)=>{
  card.addEventListener('click', ()=>{
    const pages = ['journal.html','timetable.html','reminders.html','reports.html','tests.html','quotes.html'];
    if(pages[i]) window.location.href = pages[i];
  });
});
// Journal Entries
let journalEntries = [];

function renderJournal(){
  const container = document.getElementById('journal-entries');
  container.innerHTML = journalEntries.map((e,i)=>`
    <div class="card">
      <h3>${e.title}</h3>
      <p>${e.content}</p>
      <button class="action-btn" onclick="editJournal(${i})">✏️ Edit</button>
      <button class="action-btn" onclick="deleteJournal(${i})">🗑 Delete</button>
    </div>
  `).join('');
}

// Modal functions
const journalModal = document.getElementById('journal-modal');
function openJournalModal() {
  journalModal.style.display = 'flex';
  document.getElementById('journal-title').value='';
  document.getElementById('journal-content').value='';
}
function closeJournalModal() { journalModal.style.display='none'; }

function saveJournalEntry(){
  const title = document.getElementById('journal-title').value.trim();
  const content = document.getElementById('journal-content').value.trim();
  if(title && content){
    journalEntries.push({title, content});
    renderJournal();
    closeJournalModal();
  }
}

function editJournal(index){
  const entry = journalEntries[index];
  openJournalModal();
  document.getElementById('journal-title').value = entry.title;
  document.getElementById('journal-content').value = entry.content;
  journalModal.querySelector('button').onclick = () => {
    entry.title = document.getElementById('journal-title').value.trim();
    entry.content = document.getElementById('journal-content').value.trim();
    renderJournal();
    closeJournalModal();
    // reset save button
    journalModal.querySelector('button').onclick = saveJournalEntry;
  };
}

function deleteJournal(index){
  if(confirm("Delete this entry?")){
    journalEntries.splice(index,1);
    renderJournal();
  }
}

// Initialize
window.addEventListener('load', renderJournal);// Timetable
let timetableTasks = {normal: [], exam: []};
let currentTimetableType = 'normal';
let editIndex = null;

function renderTimetable(){
  const normalContainer = document.getElementById('normal-tasks');
  const examContainer = document.getElementById('exam-tasks');

  normalContainer.innerHTML = timetableTasks.normal.map((t,i)=>`
    <div class="card">
      <h3>${t.name}</h3>
      <p>Time: ${t.time}</p>
      <button class="action-btn" onclick="editTimetable('normal',${i})">✏️ Edit</button>
      <button class="action-btn" onclick="deleteTimetable('normal',${i})">🗑 Delete</button>
    </div>`).join('');

  examContainer.innerHTML = timetableTasks.exam.map((t,i)=>`
    <div class="card">
      <h3>${t.name}</h3>
      <p>Time: ${t.time}</p>
      <button class="action-btn" onclick="editTimetable('exam',${i})">✏️ Edit</button>
      <button class="action-btn" onclick="deleteTimetable('exam',${i})">🗑 Delete</button>
    </div>`).join('');
}

const timetableModal = document.getElementById('timetable-modal');
function openTimetableModal(type){
  currentTimetableType = type;
  editIndex = null;
  document.getElementById('task-name').value = '';
  document.getElementById('task-time').value = '';
  timetableModal.style.display = 'flex';
}
function closeTimetableModal(){ timetableModal.style.display='none'; }

function saveTimetableTask(){
  const name = document.getElementById('task-name').value.trim();
  const time = document.getElementById('task-time').value;
  if(name && time){
    if(editIndex!==null){
      timetableTasks[currentTimetableType][editIndex] = {name,time};
      editIndex = null;
    } else {
      timetableTasks[currentTimetableType].push({name,time});
    }
    renderTimetable();
    closeTimetableModal();
  }
}

function editTimetable(type,index){
  currentTimetableType = type;
  editIndex = index;
  const t = timetableTasks[type][index];
  document.getElementById('task-name').value = t.name;
  document.getElementById('task-time').value = t.time;
  timetableModal.style.display='flex';
}

function deleteTimetable(type,index){
  if(confirm("Delete this task?")){
    timetableTasks[type].splice(index,1);
    renderTimetable();
  }
}

window.addEventListener('load', renderTimetable);
// Reminders
let reminders = [];
let editReminderIndex = null;

const reminderModal = document.getElementById('reminder-modal');
function openReminderModal(){
  editReminderIndex = null;
  document.getElementById('reminder-task').value='';
  document.getElementById('reminder-time').value='';
  reminderModal.style.display='flex';
}
function closeReminderModal(){ reminderModal.style.display='none'; }

function renderReminders(){
  const container = document.getElementById('reminders-container');
  container.innerHTML = reminders.map((r,i)=>`
    <div class="card">
      <h3>${r.task}</h3>
      <p>${new Date(r.time).toLocaleString()}</p>
      <button class="action-btn" onclick="editReminder(${i})">✏️ Edit</button>
      <button class="action-btn" onclick="deleteReminder(${i})">🗑 Delete</button>
    </div>
  `).join('');
}

function saveReminder(){
  const task = document.getElementById('reminder-task').value.trim();
  const time = document.getElementById('reminder-time').value;
  if(task && time){
    if(editReminderIndex!==null){
      reminders[editReminderIndex]={task,time};
      editReminderIndex=null;
    } else {
      reminders.push({task,time});
    }
    renderReminders();
    closeReminderModal();
  }
}

function editReminder(i){
  editReminderIndex=i;
  const r=reminders[i];
  document.getElementById('reminder-task').value=r.task;
  document.getElementById('reminder-time').value=r.time;
  reminderModal.style.display='flex';
}

function deleteReminder(i){
  if(confirm("Delete this reminder?")){
    reminders.splice(i,1);
    renderReminders();
  }
}

// Browser notifications for reminders (1 min before)
function checkReminders(){
  const now = new Date();
  reminders.forEach(r=>{
    const reminderTime = new Date(r.time);
    const diff = reminderTime - now;
    if(diff>0 && diff<=60000){ // 1 min
      alert(`Reminder: ${r.task}`);
    }
  });
}
setInterval(checkReminders,30000); // check every 30s
window.addEventListener('load', renderReminders);
// Reports
let reports = [];
let editReportIndex = null;

const reportModal = document.getElementById('report-modal');
function openReportModal(){
  editReportIndex=null;
  document.getElementById('report-test').value='';
  document.getElementById('report-score').value='';
  document.getElementById('report-date').value='';
  reportModal.style.display='flex';
}
function closeReportModal(){ reportModal.style.display='none'; }

function renderReports(){
  const container=document.getElementById('reports-container');
  container.innerHTML = reports.map((r,i)=>`
    <div class="card">
      <h3>${r.test}</h3>
      <p>Score: ${r.score}</p>
      <p>Date: ${r.date}</p>
      <button class="action-btn" onclick="editReport(${i})">✏️ Edit</button>
      <button class="action-btn" onclick="deleteReport(${i})">🗑 Delete</button>
    </div>
  `).join('');
}

function saveReport(){
  const test=document.getElementById('report-test').value.trim();
  const score=document.getElementById('report-score').value.trim();
  const date=document.getElementById('report-date').value;
  if(test && score && date){
    if(editReportIndex!==null){
      reports[editReportIndex]={test,score,date};
      editReportIndex=null;
    } else reports.push({test,score,date});
    renderReports();
    closeReportModal();
  }
}

function editReport(i){
  editReportIndex=i;
  const r=reports[i];
  document.getElementById('report-test').value=r.test;
  document.getElementById('report-score').value=r.score;
  document.getElementById('report-date').value=r.date;
  reportModal.style.display='flex';
}

function deleteReport(i){
  if(confirm("Delete this report?")){
    reports.splice(i,1);
    renderReports();
  }
}

window.addEventListener('load', renderReports);
// Tests
let tests = [];
let editTestIndex = null;

const testModal = document.getElementById('test-modal');
function openTestModal(){
  editTestIndex=null;
  document.getElementById('test-name').value='';
  document.getElementById('test-time').value='';
  testModal.style.display='flex';
}
function closeTestModal(){ testModal.style.display='none'; }

function renderTests(){
  const container=document.getElementById('tests-container');
  const now = new Date();
  container.innerHTML = tests.map((t,i)=>{
    const target=new Date(t.time);
    const diff=Math.max(0,target-now);
    const d=Math.floor(diff/(1000*60*60*24));
    const h=Math.floor(diff/(1000*60*60)%24);
    const m=Math.floor(diff/(1000*60)%60);
    const s=Math.floor(diff/1000%60);
    return `<div class="card">
      <h3>${t.name}</h3>
      <p>Countdown: ${d}d ${h}h ${m}m ${s}s</p>
      <button class="action-btn" onclick="editTest(${i})">✏️ Edit</button>
      <button class="action-btn" onclick="deleteTest(${i})">🗑 Delete</button>
    </div>`;
  }).join('');
}

function saveTest(){
  const name=document.getElementById('test-name').value.trim();
  const time=document.getElementById('test-time').value;
  if(name && time){
    if(editTestIndex!==null){
      tests[editTestIndex]={name,time};
      editTestIndex=null;
    } else tests.push({name,time});
    renderTests();
    closeTestModal();
  }
}

function editTest(i){
  editTestIndex=i;
  const t=tests[i];
  document.getElementById('test-name').value=t.name;
  document.getElementById('test-time').value=t.time;
  testModal.style.display='flex';
}

function deleteTest(i){
  if(confirm("Delete this test?")){
    tests.splice(i,1);
    renderTests();
  }
}

setInterval(renderTests,1000);
window.addEventListener('load', renderTests);
// Quotes
let quotesEntries = [];
let editQuoteIndex = null;

const quoteModal = document.getElementById('quote-modal');
function openQuoteModal(){ editQuoteIndex=null; document.getElementById('quote-text').value=''; document.getElementById('quote-author').value=''; quoteModal.style.display='flex'; }
function closeQuoteModal(){ quoteModal.style.display='none'; }

function renderQuotes(){
  const container=document.getElementById('quotes-container');
  container.innerHTML = quotesEntries.map((q,i)=>`
    <div class="card">
      <p>"${q.text}"</p>
      <strong>- ${q.author}</strong>
      <button class="action-btn" onclick="editQuote(${i})">✏️ Edit</button>
      <button class="action-btn" onclick="deleteQuote(${i})">🗑 Delete</button>
    </div>`).join('');
}

function saveQuote(){
  const text=document.getElementById('quote-text').value.trim();
  const author=document.getElementById('quote-author').value.trim();
  if(text && author){
    if(editQuoteIndex!==null){
      quotesEntries[editQuoteIndex]={text,author};
      editQuoteIndex=null;
    } else quotesEntries.push({text,author});
    renderQuotes();
    closeQuoteModal();
  }
}

function editQuote(i){
  editQuoteIndex=i;
  const q=quotesEntries[i];
  document.getElementById('quote-text').value=q.text;
  document.getElementById('quote-author').value=q.author;
  quoteModal.style.display='flex';
}

function deleteQuote(i){
  if(confirm("Delete this quote?")){
    quotesEntries.splice(i,1);
    renderQuotes();
  }
}

window.addEventListener('load', renderQuotes);
// ==================== DARK THEME TOGGLE ====================
(function() {
  // Get the toggle button
  const themeToggle = document.getElementById('theme-toggle');
  
  // Function to apply theme based on saved preference
  function applyTheme(theme) {
    if (theme === 'dark') {
      document.body.classList.add('dark-theme');
      if (themeToggle) themeToggle.textContent = '☀️';
    } else {
      document.body.classList.remove('dark-theme');
      if (themeToggle) themeToggle.textContent = '🌙';
    }
  }

  // Check localStorage for saved theme
  const savedTheme = localStorage.getItem('theme');
  if (savedTheme) {
    applyTheme(savedTheme);
  } else {
    // Optional: check system preference
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    applyTheme(prefersDark ? 'dark' : 'light');
  }

  // Add click event to toggle button if it exists
  if (themeToggle) {
    themeToggle.addEventListener('click', function() {
      if (document.body.classList.contains('dark-theme')) {
        document.body.classList.remove('dark-theme');
        localStorage.setItem('theme', 'light');
        themeToggle.textContent = '🌙';
      } else {
        document.body.classList.add('dark-theme');
        localStorage.setItem('theme', 'dark');
        themeToggle.textContent = '☀️';
      }
    });
  }
})();

// ==================== YOUR OTHER EXISTING CODE ====================
// (Keep your reminder checker, quote popup, etc. here)

// Example: reminder checker (already in your dashboard page)
// Make sure it doesn't throw errors on pages where it's not needed.
// You might want to conditionally run page‑specific code.