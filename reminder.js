(function() {
    const reminderURL = "http://localhost:5000/api/reminder";

    async function checkReminders() {
        try {
            const res = await fetch(reminderURL);
            const reminders = await res.json();
            const now = new Date();
            reminders.forEach(r => {
                const reminderTime = new Date(`${r.date}T${r.time}`);
                const diff = (reminderTime - now) / 1000;
                if(diff >=0 && diff < 60){
                    showPopup(`${r.title} at ${r.time}`);
                }
            });
        } catch(err) {
            console.log("Reminder fetch error:", err);
        }
    }

    function showPopup(message) {
        const popup = document.createElement("div");
        popup.className = "reminder-popup";
        popup.innerText = message;
        document.body.appendChild(popup);
        setTimeout(()=>popup.style.opacity="1", 100);
        setTimeout(()=>popup.style.opacity="0", 5000);
        setTimeout(()=>popup.remove(), 5500);
    }

    setInterval(checkReminders, 30000);
})();