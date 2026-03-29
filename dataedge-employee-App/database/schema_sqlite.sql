-- ============================================================
-- Data Edge Ltd — Employee Management Portal
-- SQLite Schema v1.0
-- ============================================================

-- Employees table
CREATE TABLE IF NOT EXISTS employees (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id      TEXT UNIQUE NOT NULL,
    name             TEXT NOT NULL,
    email            TEXT UNIQUE NOT NULL,
    password_hash    TEXT NOT NULL,
    designation      TEXT,
    department       TEXT,
    join_date        TEXT,
    phone            TEXT,
    vacation_balance INTEGER NOT NULL DEFAULT 20,
    role             TEXT NOT NULL DEFAULT 'employee',
    created_at       TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Vacation requests table
CREATE TABLE IF NOT EXISTS vacation_requests (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id  TEXT NOT NULL,
    from_date    TEXT NOT NULL,
    to_date      TEXT NOT NULL,
    days_count   INTEGER NOT NULL,
    reason       TEXT,
    status       TEXT NOT NULL DEFAULT 'pending',
    reviewed_by  TEXT,
    reviewed_at  TEXT,
    created_at   TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Notifications table
CREATE TABLE IF NOT EXISTS notifications (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    title      TEXT NOT NULL,
    message    TEXT NOT NULL,
    posted_by  TEXT,
    posted_at  TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    is_active  INTEGER NOT NULL DEFAULT 1
);

-- Notification reads (many-to-many)
CREATE TABLE IF NOT EXISTS notification_reads (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    notification_id INTEGER NOT NULL,
    employee_id     TEXT NOT NULL,
    read_at         TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (notification_id, employee_id)
);

-- Index helpers
CREATE INDEX IF NOT EXISTS idx_vr_employee ON vacation_requests(employee_id);
CREATE INDEX IF NOT EXISTS idx_vr_status ON vacation_requests(status);
CREATE INDEX IF NOT EXISTS idx_notif_active ON notifications(is_active);
CREATE INDEX IF NOT EXISTS idx_nr_employee ON notification_reads(employee_id);
