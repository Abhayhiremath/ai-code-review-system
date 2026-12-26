import React, { useState } from "react";
import { motion } from "framer-motion";

function ReviewResult({ review, suggestions }) {

  const [question, setQuestion] = useState("");

  const [reply, setReply] = useState("");

  const [loading, setLoading] = useState(false);

  if (!review) return null;

  const isGood = review.startsWith("✅");

  const isError = review.startsWith("❌ Error");

  // =========================
  // ASK AI
  // =========================

  const askAI = async () => {

    if (!question.trim()) return;

    setLoading(true);

    try {

      const response = await fetch(
        "http://127.0.0.1:5000/chat",
        {
          method: "POST",

          headers: {
            "Content-Type": "application/json",
          },

          body: JSON.stringify({
            message: question,
          }),
        }
      );

      const data = await response.json();

      setReply(data.reply);

    } catch (error) {

      setReply(
        "❌ Unable to connect to AI Assistant"
      );
    }

    setLoading(false);
  };

  return (

    <motion.div
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      transition={{ duration: 0.4 }}
    >

      {/* RESULT */}

      <h2
        style={{
          color:
            isGood
              ? "#00ff99"
              : isError
              ? "#ff4d4d"
              : "#ffae00",

          fontSize: "32px",

          marginBottom: "20px",
        }}
      >
        {review}
      </h2>

      {/* SUGGESTIONS */}

      {suggestions && suggestions.length > 0 && (

        <div className="suggestion-box">

          <h3>💡 Suggestions</h3>

          <ul>

            {suggestions.map((s, i) => (

              <motion.li
                key={i}

                initial={{
                  opacity: 0,
                  x: -20,
                }}

                animate={{
                  opacity: 1,
                  x: 0,
                }}

                transition={{
                  delay: i * 0.1,
                }}
              >
                👉 {s}
              </motion.li>

            ))}

          </ul>

        </div>
      )}

      {/* AI CHAT ASSISTANT */}

      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 0.3 }}
        className="ai-chat-box"
      >

        <h3
          style={{
            marginBottom: "15px",
            color: "#00ffff",
          }}
        >
          🤖 AI Chat Assistant
        </h3>

        {/* INPUT */}

        <div
          style={{
            display: "flex",
            gap: "10px",
            flexWrap: "wrap",
          }}
        >

          <input
            type="text"

            placeholder="Ask AI about errors, optimization, readability..."

            value={question}

            onChange={(e) =>
              setQuestion(e.target.value)
            }

            className="ai-input"
          />

          <button
            onClick={askAI}
            className="ai-btn"
          >
            Ask AI
          </button>

        </div>

        {/* LOADING */}

        {loading && (

          <p
            style={{
              marginTop: "15px",
              color: "#00ffff",
            }}
          >
            🤖 AI is thinking...
          </p>
        )}

        {/* AI REPLY */}

        {reply && (

          <motion.div
            initial={{
              opacity: 0,
              y: 10,
            }}

            animate={{
              opacity: 1,
              y: 0,
            }}

            className="ai-reply"
          >

            <strong>🤖 AI:</strong>

            <p
              style={{
                marginTop: "10px",
                lineHeight: "1.7",
              }}
            >
              {reply}
            </p>

          </motion.div>
        )}

      </motion.div>

    </motion.div>
  );
}

export default ReviewResult;