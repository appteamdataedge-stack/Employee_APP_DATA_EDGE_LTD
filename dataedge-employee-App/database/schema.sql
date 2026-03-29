-- ============================================================
-- Data Edge Ltd — Employee Management Portal
-- Schema v1.0
-- ============================================================
 
-- Employees table
CREATE TABLE IF NOT EXISTS employees (
    id               SERIAL PRIMARY KEY,
    employee_id      VARCHAR(20)  UNIQUE NOT NULL,
    name             VARCHAR(100) NOT NULL,
    email            VARCHAR(150) UNIQUE NOT NULL,
    password_hash    TEXT         NOT NULL,
    designation      VARCHAR(100),
    department       VARCHAR(100),
    join_date        DATE,
    phone            VARCHAR(20),
    vacation_balance INTEGER      NOT NULL DEFAULT 20,
    role             VARCHAR(10)  NOT NULL DEFAULT 'employee'
                         CHECK (role IN ('admin', 'employee')),
    created_at       TIMESTAMPTZ  NOT NULL DEFAULT NOW()
);
 
-- Vacation requests table
CREATE TABLE IF NOT EXISTS vacation_requests (
    id           SERIAL PRIMARY KEY,
    employee_id  VARCHAR(20)  NOT NULL REFERENCES employees(employee_id) ON DELETE CASCADE,
    from_date    DATE         NOT NULL,
    to_date      DATE         NOT NULL,
    days_count   INTEGER      NOT NULL,
    reason       TEXT,
    status       VARCHAR(10)  NOT NULL DEFAULT 'pending'
                     CHECK (status IN ('pending', 'approved', 'rejected')),
    reviewed_by  VARCHAR(20)  REFERENCES employees(employee_id),
    reviewed_at  TIMESTAMPTZ,
    created_at   TIMESTAMPTZ  NOT NULL DEFAULT NOW()
);
 
-- Notifications table
CREATE TABLE IF NOT EXISTS notifications (
    id         SERIAL PRIMARY KEY,
    title      VARCHAR(200) NOT NULL,
    message    TEXT         NOT NULL,
    posted_by  VARCHAR(20)  REFERENCES employees(employee_id),
    posted_at  TIMESTAMPTZ  NOT NULL DEFAULT NOW(),
    is_active  BOOLEAN      NOT NULL DEFAULT TRUE
);
 
-- Notification reads (many-to-many)
CREATE TABLE IF NOT EXISTS notification_reads (
    id              SERIAL PRIMARY KEY,
    notification_id INTEGER     NOT NULL REFERENCES notifications(id) ON DELETE CASCADE,
    employee_id     VARCHAR(20) NOT NULL REFERENCES employees(employee_id) ON DELETE CASCADE,
    read_at         TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (notification_id, employee_id)
);
 
-- Index helpers
CREATE INDEX IF NOT EXISTS idx_vr_employee   ON vacation_requests(employee_id);
CREATE INDEX IF NOT EXISTS idx_vr_status     ON vacation_requests(status);
CREATE INDEX IF NOT EXISTS idx_notif_active  ON notifications(is_active);
CREATE INDEX IF NOT EXISTS idx_nr_employee   ON notification_reads(employee_id);