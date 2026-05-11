// Dashboard JavaScript - Handle task management and real-time updates

// Wait for socket.io to be available
function initializeSocket() {
    if (typeof io === 'undefined') {
        console.warn('⚠️ Socket.IO not loaded, retrying in 100ms...');
        setTimeout(initializeSocket, 100);
        return;
    }

const socket = io();
let currentFilter = 'all';
let allTasks = [];

// WebSocket Connection Events
socket.on('connect', () => {
    console.log('✅ Connected to server');
    socket.emit('join', {});
    loadTasks();
    loadAnalytics();
});

socket.on('status', (data) => {
    console.log('📡 Status:', data.data);
});

socket.on('task_added', (data) => {
    console.log('✅ Task added:', data.task);
    allTasks.push(data.task);
    renderTasks();
    loadAnalytics();
});

socket.on('task_updated', (data) => {
    console.log('🔄 Task updated:', data.task);
    const index = allTasks.findIndex(t => t.id === data.task.id);
    if (index !== -1) {
        allTasks[index] = data.task;
        renderTasks();
        loadAnalytics();
    }
});

socket.on('task_deleted', (data) => {
    console.log('❌ Task deleted:', data.task_id);
    allTasks = allTasks.filter(t => t.id !== data.task_id);
    renderTasks();
    loadAnalytics();
});

socket.on('disconnect', () => {
    console.log('⚠️ Disconnected from server');
});

// Load Tasks from API
async function loadTasks() {
    try {
        const response = await fetch('/api/tasks', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json'
            }
        });

        if (response.ok) {
            const data = await response.json();
            allTasks = data.tasks || [];
            renderTasks();
            console.log('✅ Tasks loaded:', allTasks.length, 'tasks');
        } else {
            console.error('Failed to load tasks. Status:', response.status);
            showNotification('Error loading tasks', 'error');
        }
    } catch (error) {
        console.error('❌ Error loading tasks:', error);
        showNotification('Failed to load tasks', 'error');
    }
}

// Load Analytics
async function loadAnalytics() {
    try {
        const response = await fetch('/api/analytics', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json'
            }
        });

        if (response.ok) {
            const data = await response.json();
            updateAnalytics(data);
        }
    } catch (error) {
        console.error('Error:', error);
    }
}

// Update Analytics Display
function updateAnalytics(data) {
    document.getElementById('totalTasks').textContent = data.total_tasks;
    document.getElementById('completedTasks').textContent = data.completed_tasks;
    document.getElementById('pendingTasks').textContent = data.pending_tasks;
    document.getElementById('inProgressTasks').textContent = data.in_progress_tasks;
    document.getElementById('completionPercentage').textContent = data.completion_percentage.toFixed(1) + '%';
}

// Render Tasks List
function renderTasks() {
    const tasksList = document.getElementById('tasksList');
    
    let filteredTasks = allTasks;
    if (currentFilter !== 'all') {
        filteredTasks = allTasks.filter(task => task.status === currentFilter);
    }

    if (filteredTasks.length === 0) {
        tasksList.innerHTML = '<p class="no-tasks">No tasks found</p>';
        return;
    }

    tasksList.innerHTML = filteredTasks.map(task => `
        <div class="task-item ${task.status}">
            <div class="task-content">
                <div class="task-title">${escapeHtml(task.title)}</div>
                ${task.description ? `<p>${escapeHtml(task.description)}</p>` : ''}
                <div class="task-meta">
                    <span class="priority-badge priority-${task.priority}">${capitalize(task.priority)}</span>
                    <span class="status-badge">${capitalize(task.status.replace('_', ' '))}</span>
                    ${task.due_date ? `<span>📅 ${formatDate(task.due_date)}</span>` : ''}
                    <span>📝 Created: ${formatDate(task.created_at)}</span>
                </div>
            </div>
            <div class="task-actions">
                ${task.status !== 'completed' ? `
                    <button class="btn btn-sm btn-secondary" onclick="markComplete(${task.id})">✓ Complete</button>
                ` : ''}
                <button class="btn btn-sm btn-secondary" onclick="editTask(${task.id})">Edit</button>
                <button class="btn btn-sm btn-danger" onclick="deleteTask(${task.id})">Delete</button>
            </div>
        </div>
    `).join('');
}

// Add Task Form Handler
document.getElementById('taskForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();

    const title = document.getElementById('title').value.trim();
    const description = document.getElementById('description').value.trim();
    const priority = document.getElementById('priority').value;
    const dueDate = document.getElementById('dueDate').value;

    if (!title) {
        showNotification('Task title is required', 'error');
        return;
    }

    console.log('📝 Adding task:', { title, description, priority, dueDate });

    try {
        const response = await fetch('/api/tasks', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                title,
                description,
                priority,
                due_date: dueDate || null
            })
        });

        console.log('Response status:', response.status);
        const data = await response.json();
        console.log('Response data:', data);

        if (response.ok) {
            document.getElementById('taskForm').reset();
            showNotification('✅ Task added successfully!', 'success');
            console.log('✅ Task created:', data.task);
            loadTasks();
            loadAnalytics();
        } else {
            console.error('Failed to add task:', data);
            showNotification(data.error || 'Failed to add task', 'error');
        }
    } catch (error) {
        console.error('❌ Error adding task:', error);
        showNotification('Error adding task: ' + error.message, 'error');
    }
});

// Update Task Status to Completed
async function markComplete(taskId) {
    try {
        const task = allTasks.find(t => t.id === taskId);
        if (!task) return;

        const response = await fetch(`/api/tasks/${taskId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                status: 'completed'
            })
        });

        if (response.ok) {
            showNotification('Task marked as completed', 'success');
            loadTasks();
            loadAnalytics();
        } else {
            showNotification('Failed to update task', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showNotification('Error updating task', 'error');
    }
}

// Delete Task
async function deleteTask(taskId) {
    if (!confirm('Are you sure you want to delete this task?')) {
        return;
    }

    try {
        const response = await fetch(`/api/tasks/${taskId}`, {
            method: 'DELETE',
            headers: {
                'Content-Type': 'application/json'
            }
        });

        if (response.ok) {
            showNotification('Task deleted successfully', 'success');
            loadTasks();
            loadAnalytics();
        } else {
            showNotification('Failed to delete task', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showNotification('Error deleting task', 'error');
    }
}

// Edit Task (Quick Status Update)
async function editTask(taskId) {
    const task = allTasks.find(t => t.id === taskId);
    if (!task) return;

    const newStatus = prompt(
        `Update task status:\n(Current: ${task.status})\nEnter: pending, in_progress, completed, cancelled`,
        task.status
    );

    if (newStatus === null) return;

    const validStatuses = ['pending', 'in_progress', 'completed', 'cancelled'];
    if (!validStatuses.includes(newStatus)) {
        showNotification('Invalid status', 'error');
        return;
    }

    try {
        const response = await fetch(`/api/tasks/${taskId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                status: newStatus
            })
        });

        if (response.ok) {
            showNotification('Task updated successfully', 'success');
            loadTasks();
            loadAnalytics();
        } else {
            showNotification('Failed to update task', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showNotification('Error updating task', 'error');
    }
}

// Filter Tasks
document.querySelectorAll('.filter-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentFilter = btn.dataset.filter;
        renderTasks();
    });
});

// Utility Functions
function showNotification(message, type = 'info') {
    const alert = document.createElement('div');
    alert.className = `alert alert-${type}`;
    alert.innerHTML = `
        ${message}
        <button class="alert-close" onclick="this.parentElement.remove();">&times;</button>
    `;
    document.querySelector('.container').insertBefore(alert, document.querySelector('.dashboard'));
    setTimeout(() => alert.remove(), 5000);
}

function formatDate(dateString) {
    if (!dateString) return 'N/A';
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

function capitalize(text) {
    return text
        .split(' ')
        .map(word => word.charAt(0).toUpperCase() + word.slice(1))
        .join(' ');
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Initial Load
document.addEventListener('DOMContentLoaded', () => {
    loadTasks();
    loadAnalytics();
});
} // Close initializeSocket function

// Initialize socket when DOM is ready
document.addEventListener('DOMContentLoaded', initializeSocket);
