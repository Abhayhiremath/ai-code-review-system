import React from "react";

import { motion } from "framer-motion";

import CodeInput from "./components/CodeInput";

import "./App.css";

function App() {

  const features = [

    {
      icon: "🧠",
      title: "AI Code Review",
      desc:
        "Analyze code quality, syntax errors, readability and bad coding practices using AI-powered logic.",
    },

    {
      icon: "🛠",
      title: "Auto Bug Fixer",
      desc:
        "Automatically fix indentation issues, missing colons, one-line statements and formatting errors.",
    },

    {
      icon: "🤖",
      title: "AI Chat Assistant",
      desc:
        "Ask AI about syntax errors, optimization, loops, readability and debugging suggestions.",
    },
  ];

  return (

    <div className="app">

      {/* BACKGROUND GLOW */}

      <div className="background-glow glow1"></div>

      <div className="background-glow glow2"></div>

      {/* MAIN CONTAINER */}

      <div className="main-container">

        {/* HERO SECTION */}

        <motion.div
          initial={{
            opacity: 0,
            y: -40,
          }}

          animate={{
            opacity: 1,
            y: 0,
          }}

          transition={{
            duration: 0.8,
          }}
        >

          <h1 className="title">
            💻 AI Code Review Platform
          </h1>

          <p className="subtitle">

            Intelligent AI-powered code analysis,
            auto bug fixing and smart developer assistance
            for modern software development.

          </p>

        </motion.div>

        {/* FEATURE CARDS */}

        <div
          style={{
            display: "grid",
            gridTemplateColumns:
              "repeat(auto-fit, minmax(260px, 1fr))",

            gap: "24px",

            marginBottom: "45px",
          }}
        >

          {features.map((feature, index) => (

            <motion.div
              key={index}

              initial={{
                opacity: 0,
                y: 30,
              }}

              animate={{
                opacity: 1,
                y: 0,
              }}

              transition={{
                delay: index * 0.2,
                duration: 0.5,
              }}

              className="feature-card"
            >

              <div className="feature-icon">
                {feature.icon}
              </div>

              <h2 className="feature-title">
                {feature.title}
              </h2>

              <p className="feature-desc">
                {feature.desc}
              </p>

            </motion.div>

          ))}

        </div>

        {/* CODE INPUT */}

        <motion.div
          initial={{
            opacity: 0,
            y: 40,
          }}

          animate={{
            opacity: 1,
            y: 0,
          }}

          transition={{
            delay: 0.4,
            duration: 0.7,
          }}
        >

          <CodeInput />

        </motion.div>

      </div>
    </div>
  );
}

export default App;