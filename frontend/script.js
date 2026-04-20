/**
 * Smart Campus Issue Tracking System - script.js
 * High-End SaaS API-First Client
 */

const API_BASE = '/api';

// â”€â”€â”€ AUTHENTICATION HELPERS â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

async function login() {
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    const role = document.getElementById('role').value;
    const btn = document.getElementById('login-btn');

    // UI resets
    hideErrors();
    
    if (!email || !password || !role) {
        showError('role-error', 'Please fill in all fields');
        return;
    }

    try {
        // LOADING STATE: Start
        btn.disabled = true;
        btn.dataset.originalText = btn.innerText;
        btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Authenticating...';

        const res = await fetch(`/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password, role })
        });

        const data = await res.json();

        if (res.ok) {
            sessionStorage.setItem('user', JSON.stringify(data));
            // SUCCESS: Redirect based on role path
            window.location.href = `/${role}`;
        } else {
            // ERROR: Specific backend feedback
            const errorMsg = data.error || 'Login failed';
            if (errorMsg === 'Incorrect role selected') {
                showError('role-error', errorMsg);
            } else {
                showError('password-error', errorMsg);
            }
        }
    } catch (err) {
        // ERROR: Network or server not reachable
        showError('password-error', 'Server not reachable');
    } finally {
        // LOADING STATE: End
        btn.disabled = false;
        btn.innerText = btn.dataset.originalText || 'Sign In';
    }
}

async function logout() {
    await fetch(`/logout`, { method: 'POST' });
    sessionStorage.removeItem('user');
    window.location.href = 'login.html';
}

function getUser() {
    const user = sessionStorage.getItem('user');
    return user ? JSON.parse(user) : null;
}

function requireAuth(role) {
    const user = getUser();
    if (!user) {
        window.location.href = 'login.html';
        return null;
    }
    if (role && user.role !== role) {
        window.location.href = 'login.html';
        return null;
    }
    return user;
}

// â”€â”€â”€ SIDEBAR NAVIGATION LOGIC â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

function initSidebarNavigation() {
    const navItems = document.querySelectorAll('.nav-item');
    const currentPath = window.location.pathname;

    navItems.forEach(item => {
        const href = item.getAttribute('href');
        
        // Handle active state
        if (currentPath === href || (currentPath === '/' && href === '/index.html')) {
            item.classList.add('active');
        } else {
            item.classList.remove('active');
        }

        // Handle section-based smooth scrolling
        if (href && href.startsWith('#')) {
            item.addEventListener('click', (e) => {
                e.preventDefault();
                const targetId = href.substring(1);
                const targetEl = document.getElementById(targetId);
                if (targetEl) {
                    // Update active state manually for sections
                    navItems.forEach(ni => ni.classList.remove('active'));
                    item.classList.add('active');
                    
                    targetEl.scrollIntoView({ behavior: 'smooth' });
                }
            });
        }
    });
}

// â”€â”€â”€ API DATA HELPERS â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

async function apiFetch(endpoint, options = {}) {
    try {
        const res = await fetch(`${API_BASE}${endpoint}`, options);
        if (!res.ok) throw new Error('API Error');
        return await res.json();
    } catch (err) {
        console.error('Fetch Error:', err);
        return null;
    }
}

// Helper to get all issues from server
async function getIssues() {
    return await apiFetch('/issues');
}

// Helper to update an issue's status or details
async function updateIssue(id, updates) {
    return await apiFetch(`/issues/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(updates)
    });
}

// Helper to create a new issue
async function addIssue(issueData) {
    return await apiFetch('/issues', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(issueData)
    });
}

// Helper to get global stats
