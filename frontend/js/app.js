/**
 * MNCH AI Assistant - Frontend JavaScript
 *
 * Handles the chat UI and sends messages to the FastAPI backend.
 * Written in vanilla JavaScript (no frameworks).
 */

const API_BASE_URL = "http://127.0.0.1:8000";

const chatBox = document.getElementById("chat-box");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");

// Unique ID for this conversation session
let sessionId = "session_" + Date.now();

// Carry-forward state so the backend knows if the user is responding
// to an already-asked follow-up question.
let lastFollowUpQuestion = "";
let lastRequiresFollowUp = false;

/**
 * Add a message bubble to the chat box.
 * @param {string} text - The message text.
 * @param {string} sender - "user" or "bot".
 */
function addMessage(text, sender) {
    const div = document.createElement("div");
    div.className = `message ${sender}`;
    div.textContent = text;
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

/**
 * Show a typing indicator while waiting for the bot response.
 */
function showTyping() {
    const div = document.createElement("div");
    div.className = "message bot typing";
    div.id = "typing-indicator";
    div.textContent = "Assistant is typing...";
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

/**
 * Remove the typing indicator.
 */
function hideTyping() {
    const indicator = document.getElementById("typing-indicator");
    if (indicator) {
        indicator.remove();
    }
}

/**
 * Send the user's message to the backend and display the response.
 */
async function sendMessage() {
    const text = userInput.value.trim();
    if (!text) return;

    addMessage(text, "user");
    userInput.value = "";
    showTyping();

    try {
        const response = await fetch(`${API_BASE_URL}/api/chat`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                message: text,
                session_id: sessionId,
                // Carry forward the previous follow-up state so the backend
                // can detect if the user is responding to an already-asked question.
                previous_follow_up_question: lastFollowUpQuestion,
                previous_requires_follow_up: lastRequiresFollowUp,
            }),
        });

        if (!response.ok) {
            throw new Error(`Server responded with ${response.status}`);
        }

        const data = await response.json();
        hideTyping();
        addMessage(
            data.response || "Sorry, I could not process your request.",
            "bot"
        );

        // Carry the follow-up state forward for the next message.
        lastFollowUpQuestion = data.follow_up_question || "";
        lastRequiresFollowUp = data.requires_follow_up || false;
    } catch (error) {
        hideTyping();
        console.error("Error:", error);
        addMessage(
            "Unable to connect to the assistant. Please make sure the backend is running.",
            "bot"
        );
    }
}

/**
 * Handle the Enter key in the input field.
 */
function handleKeyPress(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
}

// Event listeners
sendBtn.addEventListener("click", sendMessage);
userInput.addEventListener("keypress", handleKeyPress);