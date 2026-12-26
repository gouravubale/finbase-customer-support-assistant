
import { useState, useRef, useEffect } from "react";
import "./App.css";

const API_URL =
  import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

const categories = [
  { icon: "🏦", name: "Fixed Deposits", question: "What fixed deposit options are available?" },
  { icon: "💳", name: "Payments & UPI", question: "How do UPI refunds work?" },
  { icon: "💰", name: "Credit Cards", question: "What are the credit card eligibility requirements?" },
  { icon: "💵", name: "Savings Accounts", question: "How can I open a savings account?" },
  { icon: "📋", name: "Personal Loans", question: "What are the personal loan requirements?" },
  { icon: "🔒", name: "KYC & Security", question: "What documents are required for KYC?" },
];

const suggestions = [
  "What are the fixed deposit interest rates?",
  "How can I apply for a credit card?",
  "How long does a UPI refund take?",
  "What documents are required for a personal loan?",
];

function App() {
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const bottomRef = useRef(null);
  const busyRef = useRef(false);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, loading, error]);

  async function sendMessage(value = question) {
    const text = value.trim();

    if (!text || busyRef.current) return;

    busyRef.current = true;
    setMessages((previous) => [
      ...previous,
      { role: "user", text },
    ]);

    setQuestion("");
    setError("");
    setLoading(true);

    try {
      const response = await fetch(`${API_URL}/api/chat`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          question: text,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          typeof data.detail === "string"
            ? data.detail
            : "Unable to process your request."
        );
      }

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          text: data.answer,
          sources: data.sources || [],
        },
      ]);
    } catch (err) {
      setError(
        err.message === "Failed to fetch"
          ? "Unable to connect to the backend server."
          : err.message
      );
    } finally {
      setLoading(false);
      busyRef.current = false;
    }
  }

  function newChat() {
    if (busyRef.current) return;

    setMessages([]);
    setQuestion("");
    setError("");
  }

  return (
    <div className="app-container">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-logo">F</div>
          <div>
            <h2>FinBase</h2>
            <small>Intelligent Banking</small>
          </div>
        </div>

        <button
          className="new-chat"
          onClick={newChat}
          disabled={loading}
        >
          + New Chat
        </button>

        <p className="sidebar-label">
          BANKING SERVICES
        </p>

        <nav>
          {categories.map((category) => (
            <button
              className="category"
              key={category.name}
              disabled={loading}
              onClick={() => setQuestion(category.question)}
            >
              <span>{category.icon}</span>
              {category.name}
            </button>
          ))}
        </nav>

        <div className="sidebar-footer">
          <p>FinBase AI Assistant</p>
          <small>Powered by RAG & Gemini</small>
        </div>
      </aside>

      <main className="main-content">
        <header className="header">
          <div>
            <h2>Customer Support Assistant</h2>
            <p>
              <span className="status-dot"></span>
              AI-powered banking support
            </p>
          </div>
          <span className="ai-badge">AI Assistant</span>
        </header>

        <section className="chat-area">
          {messages.length === 0 && (
            <div className="welcome">
              <div className="welcome-logo">F</div>

              <h1>How can I help you today?</h1>

              <p>
                Get answers about FinBase banking,
                payments, loans and financial services.
              </p>

              <div className="suggestions">
                {suggestions.map((item) => (
                  <button
                    key={item}
                    onClick={() => setQuestion(item)}
                  >
                    {item}
                    <span>↗</span>
                  </button>
                ))}
              </div>
            </div>
          )}

          {messages.map((message, index) => (
            <div
              className={`message ${message.role}`}
              key={index}
            >
              <div className="message-avatar">
                {message.role === "user" ? "U" : "F"}
              </div>

              <div className="message-content">
                <strong>
                  {message.role === "user"
                    ? "You"
                    : "FinBase Assistant"}
                </strong>

                <div className="message-text">
                  {message.text}
                </div>

                {message.sources?.length > 0 && (
                  <div className="sources">
                    <h4>Document Sources</h4>

                    {message.sources.map((source) => (
                      <div
                        className="source-card"
                        key={source.citation_id}
                      >
                        <strong>
                          [{source.citation_id}] {source.source}
                        </strong>
                        <small>
                          Page {source.page} · {source.category}
                        </small>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          ))}

          {loading && (
            <div className="loading">
              FinBase is searching the documents...
            </div>
          )}

          {error && (
            <div className="error-message" role="alert">
              {error}
            </div>
          )}

          <div ref={bottomRef}></div>
        </section>

        <footer className="chat-footer">
          <form
            className="input-container"
            onSubmit={(event) => {
              event.preventDefault();
              sendMessage();
            }}
          >
            <input
              type="text"
              placeholder="Ask a banking question..."
              aria-label="Banking question"
              value={question}
              maxLength={2000}
              onChange={(event) =>
                setQuestion(event.target.value)
              }
            />

            <button
              type="submit"
              disabled={loading || !question.trim()}
            >
              {loading ? "Wait..." : "Send ➤"}
            </button>
          </form>

          <p className="disclaimer">
            AI-powered support based on FinBase documents.
            Never share passwords, PINs or OTPs.
          </p>
        </footer>
      </main>
    </div>
  );
}

export default App;
