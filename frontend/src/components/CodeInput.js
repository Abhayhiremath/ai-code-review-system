import React, { useState } from "react";
import CodeMirror from "@uiw/react-codemirror";
import { python } from "@codemirror/lang-python";
import { dracula } from "@uiw/codemirror-theme-dracula";
import { motion } from "framer-motion";
import { diffLines } from "diff";
import ReviewResult from "./ReviewResult";

function CodeInput() {

  const [code, setCode] = useState("");

  const [originalCode, setOriginalCode] = useState("");

  const [review, setReview] = useState("");

  const [suggestions, setSuggestions] = useState([]);

  const [fixedCode, setFixedCode] = useState("");

  const [showFix, setShowFix] = useState(false);

  const [loading, setLoading] = useState(false);

  // =========================
  // REVIEW CODE
  // =========================

  const handleSubmit = async () => {

    setLoading(true);

    setReview("");

    setSuggestions([]);

    setFixedCode("");

    setShowFix(false);

    // SAVE ORIGINAL CODE
    setOriginalCode(code);

    try {

      const response = await fetch(
        "http://127.0.0.1:5000/review",
        {
          method: "POST",

          headers: {
            "Content-Type": "application/json",
          },

          body: JSON.stringify({ code }),
        }
      );

      const data = await response.json();

      // ERROR RESPONSE
      if (data.status === "error") {

        setReview(data.message);

        setSuggestions(data.suggestions || []);

        setFixedCode(data.fixed_code || "");
      }

      // SUCCESS RESPONSE
      else {

        setReview(data.quality);

        setSuggestions(data.suggestions || []);

        setFixedCode(data.fixed_code || "");
      }

    } catch (error) {

      setReview("❌ Backend connection failed");
    }

    setLoading(false);
  };

  // =========================
  // APPLY FIX
  // =========================

  const applyFix = () => {

    if (!fixedCode) return;

    setShowFix(true);

    // UPDATE EDITOR WITH FIXED CODE
    setCode(fixedCode);

    // CLEAR OLD REVIEW
    setReview("✅ Fixed Code Applied");
  };

  // =========================
  // DIFF VIEW
  // =========================

  const renderDiff = () => {

    const differences = diffLines(
      originalCode,
      fixedCode
    );

    return differences.map((part, index) => (

      <pre
        key={index}
        style={{

          backgroundColor:
            part.added
              ? "#123524"
              : part.removed
              ? "#401515"
              : "transparent",

          color:
            part.added
              ? "#00ff99"
              : part.removed
              ? "#ff6666"
              : "white",

          padding: "10px",

          borderRadius: "8px",

          marginBottom: "6px",

          overflowX: "auto",

          fontSize: "14px",
        }}
      >
        {part.value}
      </pre>
    ));
  };

  return (

    <motion.div
      initial={{ opacity: 0, y: 40 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.7 }}
      className="editor-container"
    >

      {/* CODE EDITOR */}

      <div className="editor-box">

        <CodeMirror
          value={code}

          height="380px"

          theme={dracula}

          extensions={[python()]}

          onChange={(value) => setCode(value)}

          basicSetup={{
            lineNumbers: true,
            highlightActiveLine: true,
            foldGutter: true,
          }}

          style={{

            border:
              review.includes("Error")
                ? "2px solid #ff4d4d"
                : "2px solid rgba(255,255,255,0.1)",

            borderRadius: "12px",

            boxShadow:
              review.includes("Error")
                ? "0 0 20px rgba(255,0,0,0.4)"
                : "0 0 20px rgba(0,255,255,0.08)",
          }}
        />

      </div>

      {/* BUTTONS */}

      <div
        style={{
          display: "flex",
          gap: "20px",
          marginTop: "25px",
          flexWrap: "wrap",
        }}
      >

        {/* REVIEW BUTTON */}

        <motion.button
          whileHover={{ scale: 1.05 }}
          whileTap={{ scale: 0.95 }}
          className="review-btn"
          onClick={handleSubmit}
        >
          🚀 Review Code
        </motion.button>

        {/* FIX BUTTON */}

        <motion.button
          whileHover={{
            scale: fixedCode ? 1.05 : 1
          }}

          whileTap={{
            scale: fixedCode ? 0.95 : 1
          }}

          className="fix-btn"

          onClick={applyFix}

          disabled={!fixedCode}

          style={{
            opacity: fixedCode ? 1 : 0.5,
            cursor:
              fixedCode
                ? "pointer"
                : "not-allowed",
          }}
        >
          🛠 Fix Code
        </motion.button>

      </div>

      {/* LOADING */}

      {loading && (

        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          style={{
            marginTop: "20px",
            color: "#00ffff",
            fontWeight: "bold",
          }}
        >
          🔄 AI Analyzing Code...
        </motion.div>
      )}

      {/* RESULT */}

      {review && (

        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ duration: 0.4 }}
          className="result-card"
        >

          <ReviewResult
            review={review}
            suggestions={suggestions}
          />

          {/* ERROR ALERT */}

          {review.includes("Error") && (

            <div
              style={{

                marginTop: "15px",

                padding: "12px",

                background:
                  "rgba(255,0,0,0.12)",

                border:
                  "1px solid #ff4d4d",

                borderRadius: "10px",

                color: "#ff8080",

                fontWeight: "bold",
              }}
            >
              ⚠ Syntax issue detected in code
            </div>
          )}

        </motion.div>
      )}

      {/* FIXED CODE SECTION */}

      {showFix && fixedCode && (

        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
          className="fix-container"
        >

          <h2
            style={{
              marginBottom: "20px",
              color: "#00ff99",
            }}
          >
            ✅ Fixed Code
          </h2>

          {/* FIXED CODE EDITOR */}

          <CodeMirror
            value={fixedCode}

            height="260px"

            theme={dracula}

            extensions={[python()]}

            editable={false}
          />

          {/* DIFF VIEW */}

          <div className="diff-box">

            <h3
              style={{
                marginBottom: "15px",
                color: "#00ffff",
              }}
            >
              🔍 Before vs After
            </h3>

            {renderDiff()}

          </div>

        </motion.div>
      )}

    </motion.div>
  );
}

export default CodeInput;