-- Guests table
CREATE TABLE guests (
    guest_id UUID PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    phone VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Reservations table
CREATE TABLE reservations (
    reservation_id UUID PRIMARY KEY,
    booking_ref VARCHAR(50) UNIQUE NOT NULL,
    property_id VARCHAR(50) NOT NULL,
    check_in DATE,
    check_out DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Conversations table
CREATE TABLE conversations (
    conversation_id UUID PRIMARY KEY,
    guest_id UUID REFERENCES guests(guest_id),
    reservation_id UUID REFERENCES reservations(reservation_id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Messages table
CREATE TABLE messages (
    message_id UUID PRIMARY KEY,
    conversation_id UUID REFERENCES conversations(conversation_id),
    source VARCHAR(50),
    message_text TEXT NOT NULL,
    query_type VARCHAR(50),
    confidence_score FLOAT,
    action VARCHAR(50),
    ai_drafted BOOLEAN DEFAULT TRUE,
    agent_edited BOOLEAN DEFAULT FALSE,
    auto_sent BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
