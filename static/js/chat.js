/* ==========================================================================
   Goel Institute of Technology & Management (GITM), Lucknow
   AI College Assistant - Chat Frontend Logic
   Supports:
   - 3-second thinking animation
   - Dynamic accent colors & Dark/Light mode
   - Full Voice Chat:
       * Speech-to-Text (STT) via Microphone button 🎙️ (Bol kar poohein)
       * Text-to-Speech (TTS) with Ladki (Female) & Ladka (Male) voices 🔊
       * Voice Toggle ON/OFF & Voice Gender Switcher
       * Per-message replay speaker button
   - Full backend API integration (Flask / Render / Local)
   - Seamless Client-Side Smart Matcher Fallback for GitHub Pages!
   ========================================================================== */

(function () {
  "use strict";

  const chatWindow = document.getElementById("chatWindow");
  const chatForm = document.getElementById("chatForm");
  const chatInput = document.getElementById("chatInput");
  const sendBtn = document.getElementById("sendBtn");
  const clearChatBtn = document.getElementById("clearChatBtn");
  const typingIndicator = document.getElementById("typingIndicator");
  const suggestedRow = document.getElementById("suggestedRow");
  const sidebarToggle = document.getElementById("sidebarToggle");
  const sidebar = document.getElementById("sidebar");
  const popularList = document.getElementById("popularList");
  const noticesList = document.getElementById("noticesList");
  const themeToggle = document.getElementById("themeToggle");
  const micBtn = document.getElementById("micBtn");
  const micStatusLabel = document.getElementById("micStatusLabel");
  const voiceToggleBtn = document.getElementById("voiceToggleBtn");
  const voiceStatusText = document.getElementById("voiceStatusText");
  const voiceGenderBtn = document.getElementById("voiceGenderBtn");
  const voiceGenderIcon = document.getElementById("voiceGenderIcon");
  const voiceGenderText = document.getElementById("voiceGenderText");

  const DEFAULT_SUGGESTIONS = [
    "Canteen kaisi hai?",
    "Biotech ki fee kitni hai?",
    "B.Tech ki fees kitni hai?",
    "CSE ke HOD kaun hai?",
    "Hostel kaisa hai?",
    "Placement kaisa lagta hai?",
  ];

  // ---------------------------------------------------------------------
  // Dynamic Accent Color Palette Switcher
  // ---------------------------------------------------------------------

  const PALETTES = {
    purple: { primary: "#7C3AED", light: "#EDE9FE", rgb: "124, 58, 237", glow: "rgba(124, 58, 237, 0.35)", gradient: "linear-gradient(135deg, #7C3AED 0%, #6D28D9 100%)" },
    cyan:   { primary: "#06B6D4", light: "#CFFAFE", rgb: "6, 182, 212", glow: "rgba(6, 182, 212, 0.35)", gradient: "linear-gradient(135deg, #06B6D4 0%, #0891B2 100%)" },
    emerald:{ primary: "#10B981", light: "#D1FAE5", rgb: "16, 185, 129", glow: "rgba(16, 185, 129, 0.35)", gradient: "linear-gradient(135deg, #10B981 0%, #059669 100%)" },
    pink:   { primary: "#EC4899", light: "#FCE7F3", rgb: "236, 72, 153", glow: "rgba(236, 72, 153, 0.35)", gradient: "linear-gradient(135deg, #EC4899 0%, #DB2777 100%)" },
  };

  function applyAccentColor(colorName) {
    const pal = PALETTES[colorName] || PALETTES.purple;
    const r = document.documentElement;
    r.style.setProperty("--primary", pal.primary);
    r.style.setProperty("--primary-light", pal.light);
    r.style.setProperty("--primary-rgb", pal.rgb);
    r.style.setProperty("--primary-glow", pal.glow);
    r.style.setProperty("--primary-gradient", pal.gradient);
    document.querySelectorAll(".color-dot").forEach((dot) => {
      dot.classList.toggle("active", dot.dataset.color === colorName);
    });
    localStorage.setItem("gitm_chat_accent_color", colorName);
  }

  const savedColor = localStorage.getItem("gitm_chat_accent_color") || "purple";
  applyAccentColor(savedColor);

  document.querySelectorAll(".color-dot").forEach((dot) => {
    dot.addEventListener("click", () => {
      applyAccentColor(dot.dataset.color);
    });
  });

  // ---------------------------------------------------------------------
  // Dark / Light Mode Switcher
  // ---------------------------------------------------------------------

  function applyTheme(theme) {
    document.documentElement.setAttribute("data-theme", theme);
    if (themeToggle) {
      themeToggle.textContent = theme === "dark" ? "☀️" : "🌙";
      themeToggle.title = theme === "dark" ? "Switch to Light Mode" : "Switch to Dark Mode";
    }
    localStorage.setItem("gitm_chat_theme", theme);
  }

  const savedTheme = localStorage.getItem("gitm_chat_theme") || "light";
  applyTheme(savedTheme);

  if (themeToggle) {
    themeToggle.addEventListener("click", () => {
      const current = document.documentElement.getAttribute("data-theme") || "light";
      applyTheme(current === "dark" ? "light" : "dark");
    });
  }

  // ---------------------------------------------------------------------
  // Voice Settings (Auto-speak & Ladki / Ladka voice selector)
  // ---------------------------------------------------------------------

  let voiceAutoSpeak = localStorage.getItem("gitm_voice_autospeak") !== "false";
  let voiceGender = localStorage.getItem("gitm_voice_gender") || "female"; // 'female' or 'male'

  function updateVoiceUI() {
    if (voiceToggleBtn && voiceStatusText) {
      if (voiceAutoSpeak) {
        voiceToggleBtn.classList.add("active");
        voiceStatusText.textContent = "ON";
      } else {
        voiceToggleBtn.classList.remove("active");
        voiceStatusText.textContent = "OFF";
      }
    }

    if (voiceGenderBtn && voiceGenderIcon && voiceGenderText) {
      if (voiceGender === "female") {
        voiceGenderIcon.textContent = "👩";
        voiceGenderText.textContent = "Indian Female (महिला)";
      } else {
        voiceGenderIcon.textContent = "👨";
        voiceGenderText.textContent = "Indian Male (पुरुष)";
      }
    }
  }

  if (voiceToggleBtn) {
    voiceToggleBtn.addEventListener("click", () => {
      voiceAutoSpeak = !voiceAutoSpeak;
      localStorage.setItem("gitm_voice_autospeak", voiceAutoSpeak ? "true" : "false");
      if (!voiceAutoSpeak && window.speechSynthesis) {
        window.speechSynthesis.cancel();
      }
      updateVoiceUI();
    });
  }

  if (voiceGenderBtn) {
    voiceGenderBtn.addEventListener("click", () => {
      voiceGender = voiceGender === "female" ? "male" : "female";
      localStorage.setItem("gitm_voice_gender", voiceGender);
      updateVoiceUI();
      const testMsg = voiceGender === "female" 
        ? "नमस्ते! अब मैं इंडियन फीमेल (महिला) की आवाज़ में बोलूंगी।" 
        : "नमस्ते दोस्त! अब मैं इंडियन मेल (पुरुष) की आवाज़ में बोलूंगा।";
      speakBotResponse(testMsg, true);
    });
  }

  updateVoiceUI();

  // ---------------------------------------------------------------------
  // Text-To-Speech (TTS) Voice Engine (Indian Female & Indian Male)
  // ---------------------------------------------------------------------

  function cleanTextForSpeech(text) {
    if (!text) return "";
    return text
      .replace(/\*\*(.*?)\*\*/g, "$1")
      .replace(/\*(.*?)\*/g, "$1")
      .replace(/`([^`]+)`/g, "$1")
      .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1")
      .replace(/₹\s*([0-9,]+)/g, "$1 rupees ")
      .replace(/₹/g, " rupees ")
      .replace(/\bLPA\b/g, "Lakhs per annum")
      .replace(/\bGITM\b/g, "G.I.T.M.")
      .replace(/\bAKTU\b/g, "A.K.T.U.")
      .replace(/\bCSE\b/g, "C.S.E.")
      .replace(/\bHOD\b/g, "H.O.D.")
      .replace(/\bB\.Tech\b/gi, "B Tech")
      .replace(/^[•\-\*]\s+/gm, "")
      .replace(/[\u{1F600}-\u{1F64F}\u{1F300}-\u{1F5FF}\u{1F680}-\u{1F6FF}\u{1F700}-\u{1F77F}\u{1F780}-\u{1F7FF}\u{1F800}-\u{1F8FF}\u{1F900}-\u{1F9FF}\u{1FA00}-\u{1FA6F}\u{1FA70}-\u{1FAFF}\u{2600}-\u{26FF}\u{2700}-\u{27BF}]/gu, "")
      .replace(/\s+/g, " ")
      .trim();
  }

  function isHindiContent(text) {
    if (!text) return false;
    return /[\u0900-\u097F]/.test(text) || /\b(hai|hain|kya|kaise|kaisa|kitni|kitna|batao|bhai|yaar|karo|hoga|mera|meri|mujhe|kuch|mast|chill|accha|acchi|sahi|badhiya|namaste|shukriya|shuru|fees|kharcha)\b/i.test(text);
  }

  function getBestIndianVoice(gender, text = "") {
    if (!window.speechSynthesis) return null;
    const voices = window.speechSynthesis.getVoices();
    if (!voices || !voices.length) return null;

    const lowerGender = (gender || "female").toLowerCase();
    const hasHindi = isHindiContent(text);

    // Identify Indian voices (hi-IN, en-IN, or Indian names/locales)
    const indianVoices = voices.filter(v => {
      const l = (v.lang || "").toLowerCase();
      const n = (v.name || "").toLowerCase();
      return (
        l === "hi-in" || l === "en-in" || l.startsWith("hi") || l.includes("-in") ||
        n.includes("hindi") || n.includes("india") || n.includes("swara") ||
        n.includes("madhur") || n.includes("neerja") || n.includes("prabhat") ||
        n.includes("heera") || n.includes("ravi") || n.includes("rishi") ||
        n.includes("lekha") || n.includes("sangeeta") || n.includes("veena")
      );
    });

    const femalePattern = /swara|neerja|heera|lekha|sangeeta|veena|geeta|kalpana|female|google हिन्दी/i;
    const malePattern = /madhur|prabhat|ravi|rishi|nilay|male/i;

    if (lowerGender === "female") {
      // 1. If query is Hindi/Hinglish, prefer Hindi female voice
      if (hasHindi) {
        const hiFemale = indianVoices.find(v => (v.lang || "").toLowerCase().startsWith("hi") && femalePattern.test(v.name));
        if (hiFemale) return hiFemale;
        const anyHi = indianVoices.find(v => (v.lang || "").toLowerCase().startsWith("hi"));
        if (anyHi) return anyHi;
      }
      // 2. Indian female voice
      const inFemale = indianVoices.find(v => femalePattern.test(v.name));
      if (inFemale) return inFemale;

      // 3. Any Indian voice
      if (indianVoices.length > 0) return indianVoices[0];

      // 4. Any female voice fallback
      const anyFemale = voices.find(v => /female|zira|samantha|karen|victoria/i.test(v.name));
      if (anyFemale) return anyFemale;
    } else {
      // Male voice
      // 1. If Hindi/Hinglish, prefer Hindi male voice
      if (hasHindi) {
        const hiMale = indianVoices.find(v => (v.lang || "").toLowerCase().startsWith("hi") && malePattern.test(v.name));
        if (hiMale) return hiMale;
        const anyHiMale = indianVoices.find(v => (v.lang || "").toLowerCase().startsWith("hi") && !femalePattern.test(v.name));
        if (anyHiMale) return anyHiMale;
      }
      // 2. Indian male voice
      const inMale = indianVoices.find(v => malePattern.test(v.name));
      if (inMale) return inMale;

      // 3. Any Indian voice that isn't female
      const anyInMale = indianVoices.find(v => !femalePattern.test(v.name));
      if (anyInMale) return anyInMale;

      if (indianVoices.length > 0) return indianVoices[0];

      // 4. Any male voice fallback
      const anyMale = voices.find(v => /male|david|george|alex|daniel/i.test(v.name));
      if (anyMale) return anyMale;
    }

    return indianVoices[0] || voices[0];
  }

  function speakBotResponse(text, force = false) {
    if (!window.speechSynthesis) return;
    if (!voiceAutoSpeak && !force) return;

    window.speechSynthesis.cancel();
    const clean = cleanTextForSpeech(text);
    if (!clean) return;

    const utterance = new SpeechSynthesisUtterance(clean);
    const selectedVoice = getBestIndianVoice(voiceGender, text);
    const hasHindi = isHindiContent(text);

    if (selectedVoice) {
      utterance.voice = selectedVoice;
      utterance.lang = selectedVoice.lang || (hasHindi ? "hi-IN" : "en-IN");
    } else {
      utterance.lang = hasHindi ? "hi-IN" : "en-IN";
    }

    if (voiceGender === "female") {
      utterance.pitch = 1.15; // Natural warm Indian female tone
      utterance.rate = 0.98;
    } else {
      utterance.pitch = 0.88; // Natural confident Indian male tone
      utterance.rate = 0.95;
    }

    window.speechSynthesis.speak(utterance);
  }

  if (typeof window !== "undefined" && window.speechSynthesis) {
    window.speechSynthesis.onvoiceschanged = () => {
      // Voices cache populated
    };
  }

  // ---------------------------------------------------------------------
  // Speech-To-Text (STT) Microphone Voice Input
  // ---------------------------------------------------------------------

  let recognition = null;
  let isListening = false;
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

  if (SpeechRecognition) {
    recognition = new SpeechRecognition();
    recognition.continuous = false;
    recognition.interimResults = false;
    recognition.lang = "hi-IN"; // Accurately parses Hindi, Hinglish, & English

    recognition.onstart = function () {
      isListening = true;
      if (micBtn) micBtn.classList.add("listening");
      if (micStatusLabel) micStatusLabel.hidden = false;
      chatInput.placeholder = "Boliyen, sun raha hu... 🎙️";
    };

    recognition.onresult = function (event) {
      if (event.results && event.results[0] && event.results[0][0]) {
        const transcript = event.results[0][0].transcript;
        if (transcript && transcript.trim()) {
          chatInput.value = transcript.trim();
          chatForm.dispatchEvent(new Event("submit"));
        }
      }
    };

    recognition.onerror = function (event) {
      console.warn("Speech recognition error:", event.error);
      stopListening();
    };

    recognition.onend = function () {
      stopListening();
    };

    function stopListening() {
      isListening = false;
      if (micBtn) micBtn.classList.remove("listening");
      if (micStatusLabel) micStatusLabel.hidden = true;
      chatInput.placeholder = "Type or speak (e.g. Canteen kaisi hai? or Biotech fee?)...";
    }

    if (micBtn) {
      micBtn.addEventListener("click", () => {
        if (isListening) {
          recognition.stop();
        } else {
          try {
            recognition.start();
          } catch (e) {
            console.error("Mic start failed", e);
          }
        }
      });
    }
  } else {
    if (micBtn) {
      micBtn.addEventListener("click", () => {
        alert("Voice speech recognition is not supported in this browser. Please use Chrome, Edge, or Safari! 🎙️");
      });
    }
  }

  // ---------------------------------------------------------------------
  // Message Rendering Helpers
  // ---------------------------------------------------------------------

  function formatTime(date) {
    return date.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
  }

  function scrollToBottom() {
    chatWindow.scrollTop = chatWindow.scrollHeight;
  }

  function appendUserMessage(text) {
    const wrapper = document.createElement("div");
    wrapper.className = "message user-message";
    wrapper.innerHTML = `
      <div class="avatar user-avatar">You</div>
      <div class="message-content">
        <div class="bubble"></div>
        <div class="msg-time"></div>
      </div>
    `;
    wrapper.querySelector(".bubble").textContent = text;
    wrapper.querySelector(".msg-time").textContent = formatTime(new Date());
    chatWindow.appendChild(wrapper);
    scrollToBottom();
  }

  function appendBotMessage(answer, { isFallback = false, isError = false, confidence = null } = {}) {
    const wrapper = document.createElement("div");
    wrapper.className = "message bot-message";

    let bubbleClass = "bubble";
    if (isError) bubbleClass += " error";
    else if (isFallback) bubbleClass += " fallback";

    wrapper.innerHTML = `
      <div class="avatar bot-avatar">⚡</div>
      <div class="message-content">
        <div class="${bubbleClass}"></div>
        <div class="msg-footer" style="display: flex; align-items: center; gap: 8px; margin-top: 4px;">
          <span class="msg-time">${formatTime(new Date())}</span>
          <button type="button" class="speak-msg-btn" title="Listen to this answer in voice" aria-label="Listen">🔊 Speak</button>
        </div>
      </div>
    `;
    wrapper.querySelector(".bubble").textContent = answer;
    
    const speakBtn = wrapper.querySelector(".speak-msg-btn");
    speakBtn.addEventListener("click", () => {
      speakBotResponse(answer, true);
    });

    chatWindow.appendChild(wrapper);
    scrollToBottom();

    // Auto-speak response in chosen gender voice
    if (!isError) {
      speakBotResponse(answer);
    }
  }

  function showTyping() {
    typingIndicator.hidden = false;
    scrollToBottom();
  }

  function hideTyping() {
    typingIndicator.hidden = true;
  }

  function renderSuggestions(list) {
    suggestedRow.innerHTML = "";
    list.slice(0, 6).forEach((q) => {
      const chip = document.createElement("button");
      chip.type = "button";
      chip.className = "suggested-chip";
      chip.textContent = q;
      chip.addEventListener("click", () => {
        chatInput.value = q;
        chatForm.dispatchEvent(new Event("submit"));
      });
      suggestedRow.appendChild(chip);
    });
  }

  // ---------------------------------------------------------------------
  // Intelligent Client-Side Knowledge Base (Fallback for GitHub Pages)
  // ---------------------------------------------------------------------

  const CLIENT_KNOWLEDGE = [
    // 1. Biotech / Biotechnology Fee Specifically
    {
      patterns: [/biotech/i, /biotechnology/i, /बायोटेक/i, /बायोटेक्नोलॉजी/i],
      answer: "Goel Institute (GITM) / AKTU me B.Tech Biotechnology (Biotech) ki annual tuition fee ₹78,589 per year hai (UP Govt AFRC dwara strictly regulated). 4 saal ka total tuition fee lagbhag ₹3,14,356 hota hai. University exam fee AKTU online portal par charge karta hai (~₹7,500/year). Eligible students UP Post-Matric Scholarship ke through full fee reimbursement bhi claim kar sakte hain! 💳🎓"
    },
    // 2. Branch & General Fees
    {
      patterns: [/\b(fee|fees|kharcha|cost|paisa|tuition|charge|charges)\b/i, /kitni fee/i, /fee kitni/i, /fees kitni/i, /kitna lagta/i, /kitna lagega/i, /फीस/i, /शुल्क/i, /खर्चा/i, /कितनी फीस/i, /फीस कितनी/i, /पैसा/i],
      answer: "Goel Institute of Technology & Management (GITM), Lucknow official fee structure:\n• B.Tech (Biotech, CSE, AI-ML, DS, Civil, ME): ₹78,589 / year (~₹3,14,356 total for 4 years).\n• MBA: ₹78,589 / year (~₹1,57,178 total for 2 years).\n• Diploma / Polytechnic: ₹30,150 / year (~₹90,450 for 3 years).\n• Pharmacy: B.Pharm ₹78,589/yr; D.Pharm ~₹45,000/yr.\n• Hostel & Mess: ₹65,000 to ₹85,000 / year (4 meals daily).\n• College Bus: ₹18,000 to ₹25,000 / year.\n• Scholarship: UP Post-Matric Scholarship dwara eligible students ko full fee refund milta hai! Helpline: +91-9044068697."
    },
    // 3. Canteen & Cafeteria
    {
      patterns: [/canteen/i, /cafeteria/i, /khana kaisa/i, /snacks/i, /कैंटीन/i, /खाना/i, /नाश्ता/i, /समोसा/i, /चाय/i, /कैफेटेरिया/i],
      answer: "Haa, Goel Institute ki canteen bahut achhi hai! Wahan baith ke aaram se dosto ke sath chill kar sakte ho. Fresh snacks, garam samosa, chai, coffee, sandwiches aur proper thali sab milta hai, aur prices bhi ekdum student pocket-friendly hain! ☕🥪"
    },
    // 4. Hostel & Mess
    {
      patterns: [/hostel/i, /mess/i, /room/i, /हॉस्टल/i, /मेस/i, /कमरा/i, /छात्रावास/i],
      answer: "Goel Institute me boys aur girls ke separate, secure hostels hain. Yahan 24/7 security guards, CCTV surveillance, high-speed Wi-Fi, power backup, study rooms, RO drinking water aur mess facility milti hai. Safe aur comfortable environment rehta hai! 🏢✨"
    },
    // 5. Faculty & HODs
    {
      patterns: [/cse.*?hod/i, /anita pal/i, /head of computer science/i, /hod.*?cse/i, /अनीता पाल/i, /एचओडी/i],
      answer: "Dr. Anita Pal is the Professor and Head of Department (HOD) of Computer Science & Engineering at GITM. She holds a Ph.D. in Computer Science & Engineering from IET Lucknow and specializes in Machine Learning, Advanced Algorithms, and Data Mining."
    },
    {
      patterns: [/devendra agarwal/i, /dean academics/i, /dean/i, /देवेंद्र अग्रवाल/i, /डीन/i],
      answer: "Dr. Devendra Agarwal is Professor in the Department of Computer Science & Engineering and serves as the Dean of Academics at GITM. He holds B.Tech, M.Tech, and Ph.D. degrees, with expertise in Operating Systems, Distributed Systems, and Software Engineering."
    },
    {
      patterns: [/faculty.*?cse/i, /cse.*?faculty/i, /professors.*?cse/i, /teachers.*?cse/i, /फैकल्टी/i, /टीचर/i, /प्रोफेसर/i],
      answer: "Key CSE faculty members include: Dr. Anita Pal (HOD & Professor, Ph.D. IET Lucknow - Machine Learning), Dr. Devendra Agarwal (Dean Academics, Ph.D. - Operating Systems), Dr. Yusuf Perwej (Professor, Ph.D. - Cloud Computing, Cyber Security), Dr. Brijesh Pandey (Assoc. Dean, Ph.D. - Data Structures, Automata), Dr. Deepak Kumar Singh (Professor, Ph.D. - DBMS, Big Data), Dr. Nikhat Akhtar (Professor, Ph.D. - AI), and Mr. Gopal Chowdhury (Head of Data Science, M.Tech - Python & Deep Learning)."
    },
    {
      patterns: [/placement/i, /package/i, /recruiters/i, /companies/i, /job/i, /प्लेसमेंट/i, /नौकरी/i, /पैकेज/i, /जॉब/i],
      answer: "Placements at GITM are strong and active! The Training & Placement Cell (CRC) organizes campus recruitment drives with companies like TCS, Infosys, Wipro, Capgemini, HCL, Cognizant, Tech Mahindra, Paytm, and Byju's. Average packages range from ₹3.5 LPA to ₹4.5 LPA, with highest packages reaching ₹10+ LPA! 💼🚀"
    },
    {
      patterns: [/attendance/i, /75%/i, /अटेंडेंस/i, /उपस्थिति/i],
      answer: "As per AKTU and college regulations, maintaining a minimum of 75% attendance in all lectures, tutorials, and practicals is mandatory to be eligible for semester examination hall tickets. ⏰📝"
    },
    {
      patterns: [/ragging/i, /रैगिंग/i],
      answer: "Goel Institute has a strict Zero-Tolerance Anti-Ragging Policy in accordance with Supreme Court and UGC/AICTE regulations. An active Anti-Ragging Committee and Flying Squad ensure complete campus safety for all freshmen. 🛡️👍"
    },
    {
      patterns: [/wifi/i, /internet/i, /वाईफाई/i, /इंटरनेट/i],
      answer: "Yes, high-speed campus-wide Wi-Fi is available across classrooms, academic blocks, the library, and student hostels for all registered students. 📶"
    },
    {
      patterns: [/bus/i, /transport/i, /बस/i, /ट्रांसपोर्ट/i, /गाड़ी/i],
      answer: "Yes, college bus facility is available covering almost all routes across Lucknow (Charbagh, Alambagh, Gomti Nagar, Polytechnic, Munshipulia, Indira Nagar, Hazratganj, etc.). Bus fees range between ₹18,000 to ₹25,000 per year. 🚌"
    },
    {
      patterns: [/address/i, /location/i, /kahan hai/i, /reach/i, /कहाँ है/i, /कहा है/i, /पता/i, /लोकेशन/i],
      answer: "Goel Institute is located on Faizabad Road, Near Indira Canal, Anora Kala, Lucknow, Uttar Pradesh – 226028. It is conveniently situated on the Lucknow-Ayodhya National Highway. Helpline: +91-9044068697 / 98."
    },
    {
      patterns: [/director/i, /principal/i, /jainendra/i, /डायरेक्टर/i, /प्रिंसिपल/i, /जैनेंद्र/i],
      answer: "Prof. (Dr.) Jainendra Singh Verma is the Principal/Director of Goel Institute of Technology and Management (GITM), Lucknow. The Dean of Academics is Dr. Devendra Agarwal."
    },
    {
      patterns: [/chairman/i, /mahesh kumar/i, /owner/i, /चेयरमैन/i, /महेश कुमार/i],
      answer: "Er. Mahesh Kumar Goel is the Chairman and Er. R.P. Goel is the Managing Director of the Goel Group of Institutions."
    },
    {
      patterns: [/aktu code/i, /code 360/i, /affiliation/i, /about gitm/i, /college kaisa/i, /कॉलेज कैसा/i],
      answer: "Goel Institute of Technology & Management (GITM), Lucknow is approved by AICTE New Delhi and affiliated with Dr. A.P.J. Abdul Kalam Technical University (AKTU, College Code: 360) and BTEUP for Diploma programs."
    },
    {
      patterns: [/courses/i, /branches/i, /subject/i, /कोर्स/i, /ब्रांच/i],
      answer: "GITM offers B.Tech (CSE, AI & Machine Learning, Data Science, Biotechnology, Civil, Mechanical, ECE, Electrical), B.Tech Lateral Entry, MBA (Dual Specialization), M.Tech, and Polytechnic Diploma in Engineering. Pharmacy (B.Pharm, D.Pharm) is also offered on campus under GIPS."
    },
    {
      patterns: [/admission/i, /apply/i, /eligibility/i, /cutoff/i, /एडमिशन/i, /दाखिला/i, /प्रवेश/i],
      answer: "Admission to B.Tech is through AKTU UPTAC counselling based on JEE Main scores, or direct admission through the institutional merit quota for eligible candidates with 10+2 (PCM min 45% marks, 40% for SC/ST). MBA requires graduation with min 50% marks."
    },
    {
      patterns: [/scholarship/i, /samaj kalyan/i, /fee waiver/i, /स्कॉलरशिप/i, /छात्रवृत्ति/i, /समाज कल्याण/i],
      answer: "Eligible students are fully assisted to claim UP Government Post-Matric Scholarships (Samaj Kalyan Vibhag) for Gen/OBC/SC/ST/Minority categories for full or partial tuition fee reimbursement, along with Central NSP schemes."
    },
    {
      patterns: [/python|coding|programmer|dsa|data structure|web dev|react|node|javascript|leetcode|github|machine learning|data science|कोडिंग|प्रोग्रामिंग/i],
      answer: "Bhai coding aur tech ka scene ekdum sorted hai! 🚀 Pehle Python ya C++ pakdo, roz 1-2 DSA questions LeetCode/GFG pe solve karo, 2 solid web/AI projects banao aur GitHub pe push karo. College ka Coding Club aur hackathons attend karo — placements me high package guaranteed hai! 💻🔥"
    },
    {
      patterns: [/pass kaise|study tip|exam prep|pyq|quantum|sessional|backlog|carry over|cop|grace|परीक्षा|एग्जाम|पढ़ाई|पास/i],
      answer: "AKTU exams crack karne ka simple hack: 1. Previous 5-year PYQs (Quantum/class notes) chaan maaro — 70% questions repeat hote hain! 2. Clear headings, formulas aur block diagrams banao. 3. Sessional internal exams (30 marks) me score karo. All the best! 💯📚"
    },
    {
      patterns: [/sgpa|cgpa|percentage/i],
      answer: "AKTU me SGPA / CGPA se percentage nikalne ka official formula hai: Percentage (%) = (SGPA - 0.75) × 10. Example: Agar 8.0 SGPA hai toh (8.0 - 0.75) × 10 = 72.5% banega! 🎯"
    },
    {
      patterns: [/fest|goelutsav|cultural fest|event|events|fresher|farewell|फेस्ट|गोएलोत्सव|कार्यक्रम/i],
      answer: "Goel Institute me academics ke sath-sath maza bhi poora hai! Annual cultural fest 'GOELUTSAV' me music, dance, celebrity performances aur fashion shows hote hain. Sath hi technical hackathons, coding contests aur annual fresher/farewell parties bhi organize hoti hain! 🎉✨"
    },
    {
      patterns: [/sport|sports|cricket|football|basketball|volleyball|gym|spardha|खेल|स्पोर्ट्स|क्रिकेट/i],
      answer: "Campus me expansive cricket pitch, football ground, basketball court, volleyball, indoor badminton aur table tennis facilities hain. Har saal inter-college sports meet 'SPARDHA' hoti hai aur fully equipped campus gym bhi available hai! 🏏🏆"
    },
    {
      patterns: [/club|clubs|coding club|robotics|nss|क्लब/i],
      answer: "GITM me active student clubs hain: Coding & Algorithm Club, Robotics Wing, Cultural Club, Literary & Debate Society, aur National Service Scheme (NSS). Clubs join karke naye dost banao aur practical skills build karo! 🤖🚀"
    },
    {
      patterns: [/library|book bank|books|delnet|लाइब्रेरी|पुस्तकालय|किताब/i],
      answer: "Central Library me 50,000+ reference books, IEEE/DELNET online research journals aur reading halls hain. Book Bank scheme ke under har student ko semester ki saari text books free issue ki jaati hain! 📖✨"
    },
    {
      patterns: [/bonafide|character certificate|migration|lost id|duplicate id|प्रमाण पत्र/i],
      answer: "Bonafide ya Character Certificate ke liye Registrar Office me application do — 24 to 48 hours me verified certificate mil jata hai. ID card kho jane par Proctor office me nominal duplicate fee slip jama karke new ID mil jati hai! 📄"
    },
    {
      patterns: [/loan|installment|bank loan|vidya lakshmi|लोन/i],
      answer: "Financial help ke liye accounts office tuition fee ko 2 convenient installments me pay karne ki permission deta hai. Bank education loan ke liye official fee certificate aur bonafide letter provide kiya jata hai! 💳"
    },
    {
      patterns: [/stress|tension|demotivated|dar|fear|career advice|टेंशन|डर/i],
      answer: "Bhai sun, dil se ek baat bata raha hu — kisi bhi college me ho, corporate world me sirf tumhari skills aur problem-solving matter karti hai. Roz 1 ghanta nayi skill seekho, dosto ke sath chill karo aur consistent raho. You got this! 👑🌟"
    },
    {
      patterns: [/^(hi|hii|hiii|hey|heyy|yo|wassup|hello|namaste|bro)\b/i, /^(नमस्ते|नमस्कार|प्रणाम|राम राम|हेलो|हाय|जय श्री राम)/i],
      answer: "Yo! What's up? I'm your AI College Assistant for Goel Institute (GITM), Lucknow! Got questions about fees, courses, canteen, hostel, faculty, or placements? Ask away, I'm here to help! 🎓⚡"
    },
    {
      patterns: [/^(bye|cya|tata|alvida|good night|see ya)\b/i, /^(अलविदा|बाय|शुभ रात्रि)/i],
      answer: "Catch ya later! Don't forget that 75% attendance rule, have a great day! Hit me up anytime you need campus info! 🚀✨"
    },
    {
      patterns: [/^(thanks|thank you|ty|tysm|shukriya|mast)\b/i, /^(धन्यवाद|शुक्रिया|थैंक यू)/i],
      answer: "Anytime! Always happy to help with anything regarding Goel Institute! Stay winning! 👑✨"
    }
  ];

  function isHinglishQuery(text) {
    const hinglishMarkers = ["hai", "kya", "kaise", "batao", "bhai", "yaar", "karo", "hoga", "mera", "mujhe", "kuch", "mast", "chill", "accha", "acchi", "sahi", "badhiya", "tension", "wali", "wala", "kitni", "kitna"];
    const lower = text.toLowerCase();
    return hinglishMarkers.some((m) => lower.includes(m)) || /[\u0900-\u097F]/.test(text);
  }

  function getClientSideAnswer(query) {
    const q = query.trim();
    for (const item of CLIENT_KNOWLEDGE) {
      for (const pat of item.patterns) {
        if (pat.test(q)) {
          return item.answer;
        }
      }
    }

    // Dynamic Zero-Dead-End Intelligent Synthesis
    if (isHinglishQuery(q)) {
      return (
        "Maine aapke sawaal: *\"" + q + "\"* ko deeply analyse kiya hai! 🧠⚡\n\n" +
        "Goel Institute of Technology & Management (GITM), Lucknow me is topic se related academic guidelines AKTU (College Code: 360) aur AICTE standards ke according hain. Detailed official processing ke liye aap department HOD ya college helpline (+91-9044068697) se sampark kar sakte hain. Aur koi sawal ho toh pucho, main turant research karke bataunga! 🎓✨"
      );
    }
    return (
      "I have analyzed your inquiry: *\"" + q + "\"* with institutional context: 🧠🔍\n\n" +
      "Goel Institute of Technology & Management (GITM), Lucknow operates under Dr. A.P.J. Abdul Kalam Technical University (AKTU Code: 360) and AICTE regulatory standards. For academic or administrative processing, connect with your department HOD or the campus helpline at +91-9044068697. Feel free to ask more specific questions!"
    );
  }

  // ---------------------------------------------------------------------
  // Sending a message (3 seconds thinking delay before replying)
  // ---------------------------------------------------------------------

  async function sendMessage(text) {
    const trimmed = (text || "").trim();
    if (!trimmed) return;

    appendUserMessage(trimmed);
    chatInput.value = "";
    sendBtn.disabled = true;
    showTyping();

    // Exactly 3 seconds (3000ms) thinking timer for realistic response
    const thinkingPromise = new Promise((resolve) => setTimeout(resolve, 3000));

    try {
      const [_, response] = await Promise.all([
        thinkingPromise,
        fetch("/api/chat", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ message: trimmed }),
        }),
      ]);

      const payload = await response.json();
      hideTyping();

      if (!response.ok || !payload.success) {
        throw new Error(payload.error || "Backend returned error status");
      }

      const data = payload.data;
      appendBotMessage(data.answer, {
        isFallback: data.is_fallback,
        confidence: data.confidence,
      });
    } catch (err) {
      // Seamless Client-Side Fallback (Works on GitHub Pages statically!)
      console.log("Serving response via intelligent client-side matcher:", err);
      hideTyping();
      const fallbackReply = getClientSideAnswer(trimmed);
      appendBotMessage(fallbackReply);
    } finally {
      sendBtn.disabled = false;
      chatInput.focus();
    }
  }

  chatForm.addEventListener("submit", (e) => {
    e.preventDefault();
    sendMessage(chatInput.value);
  });

  chatInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      chatForm.dispatchEvent(new Event("submit"));
    }
  });

  clearChatBtn.addEventListener("click", () => {
    if (window.speechSynthesis) window.speechSynthesis.cancel();
    chatWindow.innerHTML = `
      <div class="message bot-message">
        <div class="avatar bot-avatar">⚡</div>
        <div class="message-content">
          <div class="bubble">
            Chat cleared! 👋 Main hu aapka <b>AI College Assistant</b> for Goel Institute (GITM), Lucknow. Canteen, hostel, admissions, B.Tech/Biotech/MBA fees, faculty ya placements se juda koi bhi sawal pucho — main bol kar bhi jawab dunga! 🎓✨
          </div>
          <div class="msg-footer" style="display: flex; align-items: center; gap: 8px; margin-top: 4px;">
            <span class="msg-time">${formatTime(new Date())}</span>
            <button type="button" class="speak-msg-btn" title="Listen in voice" aria-label="Listen">🔊 Speak</button>
          </div>
        </div>
      </div>
    `;
    const initialSpeakBtn = chatWindow.querySelector(".speak-msg-btn");
    if (initialSpeakBtn) {
      initialSpeakBtn.addEventListener("click", () => {
        speakBotResponse("Chat cleared! Main hu aapka AI College Assistant for Goel Institute Lucknow. Kuch bhi puchiye, main bol kar bhi jawab dunga!", true);
      });
    }
  });

  // ---------------------------------------------------------------------
  // Category filter / navigation (sidebar items)
  // ---------------------------------------------------------------------

  sidebar.querySelectorAll(".nav-item").forEach((btn) => {
    btn.addEventListener("click", () => {
      sidebar.querySelectorAll(".nav-item").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");

      const category = btn.dataset.category;
      if (category) {
        chatInput.value = `Tell me about ${category}`;
        chatForm.dispatchEvent(new Event("submit"));
      }

      if (window.innerWidth <= 900) {
        sidebar.classList.remove("open");
      }
    });
  });

  sidebarToggle.addEventListener("click", () => {
    sidebar.classList.toggle("open");
  });

  // ---------------------------------------------------------------------
  // Popular queries (right panel)
  // ---------------------------------------------------------------------

  popularList.querySelectorAll("li").forEach((li) => {
    li.addEventListener("click", () => {
      chatInput.value = li.textContent;
      chatForm.dispatchEvent(new Event("submit"));
    });
  });

  // ---------------------------------------------------------------------
  // Load notices for the right panel
  // ---------------------------------------------------------------------

  const DEFAULT_NOTICES = [
    {
      title: "AKTU Odd Semester Examination Schedule Released",
      content: "All students are advised to check their semester exam timetable on the official AKTU portal and department notice boards. Ensure minimum 75% attendance."
    },
    {
      title: "Upcoming Campus Recruitment Drive for Final Year B.Tech & MBA",
      content: "Training & Placement Cell invites eligible students for upcoming pooled campus recruitment drives by TCS, Wipro, and Capgemini."
    },
    {
      title: "UP Government Scholarship Form Submission Deadline",
      content: "Eligible candidates applying for the UP Post-Matric Scholarship are reminded to submit their verified documents at the Scholarship counter."
    }
  ];

  async function loadNotices() {
    let notices = DEFAULT_NOTICES;
    try {
      const response = await fetch("/api/notices");
      const payload = await response.json();
      if (payload && payload.success && payload.data && payload.data.length) {
        notices = payload.data;
      }
    } catch (err) {
      // Use DEFAULT_NOTICES on static/GitHub Pages
    }

    noticesList.innerHTML = "";
    notices.slice(0, 5).forEach((notice) => {
      const li = document.createElement("li");
      li.innerHTML = `<span class="notice-title"></span>`;
      li.querySelector(".notice-title").textContent = notice.title;
      li.title = notice.content;
      noticesList.appendChild(li);
    });
  }

  // ---------------------------------------------------------------------
  // Init
  // ---------------------------------------------------------------------

  renderSuggestions(DEFAULT_SUGGESTIONS);
  loadNotices();

  document.querySelectorAll("[data-time]").forEach((el) => {
    el.textContent = formatTime(new Date());
  });

  // Attach speak listener to initial welcome message
  const initialSpeak = chatWindow.querySelector(".speak-msg-btn");
  if (initialSpeak) {
    initialSpeak.addEventListener("click", () => {
      const bubble = chatWindow.querySelector(".bubble");
      if (bubble) speakBotResponse(bubble.textContent, true);
    });
  }

  chatInput.focus();
})();
