document.addEventListener('DOMContentLoaded', () => {
    const taskInput = document.getElementById('taskInput');
    const addBtn = document.getElementById('addBtn');
    const taskList = document.getElementById('taskList');
    const taskCount = document.getElementById('taskCount');
    const clearAll = document.getElementById('clearAll');

    // State
    let tasks = JSON.parse(localStorage.getItem('tasks')) || [];

    // Initialize
    renderTasks();

    // Event Listeners
    addBtn.addEventListener('click', addTask);
    
    taskInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') addTask();
    });

    clearAll.addEventListener('click', () => {
        if (tasks.length === 0) return;
        if (confirm('Apakah Anda yakin ingin menghapus semua tugas?')) {
            tasks = [];
            saveAndRender();
        }
    });

    // Functions
    function addTask() {
        const text = taskInput.value.trim();
        if (text === '') {
            alert('Deskripsi tugas tidak boleh kosong!');
            return;
        }

        const newTask = {
            id: Date.now(),
            text: text,
            createdAt: new Date().toISOString()
        };

        tasks.unshift(newTask); // Add to beginning
        taskInput.value = '';
        saveAndRender();
        
        // Focus back to input
        taskInput.focus();
    }

    function deleteTask(id) {
        const index = tasks.findIndex(t => t.id === id);
        if (index !== -1) {
            const element = document.querySelector(`[data-id="${id}"]`);
            element.classList.add('removing');
            
            setTimeout(() => {
                tasks.splice(index, 1);
                saveAndRender();
            }, 300);
        }
    }

    function saveAndRender() {
        localStorage.setItem('tasks', JSON.stringify(tasks));
        renderTasks();
    }

    function renderTasks() {
        taskList.innerHTML = '';
        
        if (tasks.length === 0) {
            taskList.innerHTML = `
                <div class="empty-state" style="text-align: center; padding: 2rem; color: var(--text-muted);">
                    <i class="fas fa-clipboard-list" style="font-size: 3rem; margin-bottom: 1rem; opacity: 0.2;"></i>
                    <p>Belum ada tugas.</p>
                </div>
            `;
        } else {
            tasks.forEach((task, index) => {
                const li = document.createElement('li');
                li.className = 'task-item';
                li.setAttribute('data-id', task.id);
                li.innerHTML = `
                    <div class="task-content">
                        <span class="task-text">${task.text}</span>
                    </div>
                    <button class="delete-btn" onclick="deleteTask(${task.id})">
                        <i class="fas fa-trash-alt"></i>
                    </button>
                `;
                taskList.appendChild(li);
            });
        }
        
        taskCount.textContent = `${tasks.length} Tugas`;
    }

    // Make deleteTask global so onclick works
    window.deleteTask = deleteTask;
});
