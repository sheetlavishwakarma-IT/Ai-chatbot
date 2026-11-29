/* ==========================================================================
   Goel Institute of Technology & Management (GITM), Lucknow
   AI College Assistant - Chat Frontend Logic
   Supports:
   - 3-second thinking animation
   - Dynamic accent colors & Dark/Light mode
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
  const sidebar = document.getElementById("sidebar");
  const sidebarToggle = document.getElementById("sidebarToggle");
  const popularList = document.getElementById("popularList");
  const noticesList = document.getElementById("noticesList");
  const themeToggle = document.getElementById("themeToggle");
  const colorDots = document.querySelectorAll(".color-dot");

  const DEFAULT_SUGGESTIONS = [
    "Canteen kaisi hai?",
    "B.Tech ki fees kitni hai?",
    "CSE ke HOD kaun hai?",
    "Hostel kaisa hai?",
    "Placement kaisa lagta hai?",
  ];

  // ---------------------------------------------------------------------
  // Theme & Color Switcher Functions
  // ---------------------------------------------------------------------

  const savedTheme = localStorage.getItem("college-bot-theme") || "light";
  document.documentElement.setAttribute("data-theme", savedTheme);
  updateThemeIcon(savedTheme);

  if (themeToggle) {
    themeToggle.addEventListener("click", () => {
      const current = document.documentElement.getAttribute("data-theme") || "light";
      const next = current === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      localStorage.setItem("college-bot-theme", next);
      updateThemeIcon(next);
    });
  }

  function updateThemeIcon(theme) {
    if (themeToggle) {
      themeToggle.textContent = theme === "dark" ? "☀️" : "🌙";
    }
  }

  const savedColor = localStorage.getItem("college-bot-color") || "purple";
  applyAccentColor(savedColor);

  colorDots.forEach((dot) => {
    dot.addEventListener("click", () => {
      const color = dot.getAttribute("data-color");
      applyAccentColor(color);
      localStorage.setItem("college-bot-color", color);
    });
  });

  function applyAccentColor(color) {
    document.documentElement.setAttribute("data-color", color);
    colorDots.forEach((dot) => {
      if (dot.getAttribute("data-color") === color) {
        dot.classList.add("active");
      } else {
        dot.classList.remove("active");
      }
    });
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
        <div class="msg-time"></div>
      </div>
    `;
    wrapper.querySelector(".bubble").textContent = answer;
    wrapper.querySelector(".msg-time").textContent = formatTime(new Date());
    chatWindow.appendChild(wrapper);
    scrollToBottom();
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
    list.slice(0, 5).forEach((q) => {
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
    {
      patterns: [/canteen/i, /cafeteria/i, /khana kaisa/i, /snacks/i],
      answer: "Haa, Goel Institute ki canteen bahut achhi hai! Wahan baith ke aaram se dosto ke sath chill kar sakte ho. Fresh snacks, garam samosa, chai, coffee, sandwiches aur proper thali sab milta hai, aur prices bhi ekdum student pocket-friendly hain! ☕🥪"
    },
    {
      patterns: [/hostel/i, /mess/i, /room/i],
      answer: "Goel Institute me boys aur girls ke separate, secure hostels hain. Yahan 24/7 security guards, CCTV surveillance, high-speed Wi-Fi, power backup, study rooms, RO drinking water aur mess facility milti hai. Safe aur comfortable environment rehta hai! 🏢✨"
    },
    {
      patterns: [/b\.?tech.*?fee/i, /fee.*?b\.?tech/i, /engineering.*?fee/i, /fees kitni/i, /fee structure/i],
      answer: "The annual tuition fee for B.Tech (all branches including CSE, AI-ML, Data Science, Civil, ME) at GITM is ₹78,589 per year, regulated by AFRC, UP Government. Total 4-year tuition fee is approximately ₹3,14,356. (University exam fees are charged separately by AKTU)."
    },
    {
      patterns: [/mba.*?fee/i, /fee.*?mba/i],
      answer: "The tuition fee for the 2-year MBA program at GITM Lucknow is ₹78,589 per year (₹1,57,178 total for 2 years) as regulated by the AFRC / UP State Government."
    },
    {
      patterns: [/diploma.*?fee/i, /polytechnic.*?fee/i],
      answer: "The tuition fee for 3-year Diploma / Polytechnic engineering courses at GITM is approximately ₹30,150 per year (~₹90,450 total) as prescribed by BTEUP/State Government norms."
    },
    {
      patterns: [/pharmacy.*?fee/i, /b\.?pharm/i, /d\.?pharm/i],
      answer: "Under the Goel Group (GIPS): B.Pharm tuition fee is ₹78,589 per year (4 years), and D.Pharm is approximately ₹45,000 per year (2 years)."
    },
    {
      patterns: [/cse.*?hod/i, /anita pal/i, /head of computer science/i, /hod.*?cse/i],
      answer: "Dr. Anita Pal is the Professor and Head of Department (HOD) of Computer Science & Engineering at GITM. She holds a Ph.D. in Computer Science & Engineering from IET Lucknow and specializes in Machine Learning, Advanced Algorithms, and Data Mining."
    },
    {
      patterns: [/devendra agarwal/i, /dean academics/i, /dean/i],
      answer: "Dr. Devendra Agarwal is Professor in the Department of Computer Science & Engineering and serves as the Dean of Academics at GITM. He holds B.Tech, M.Tech, and Ph.D. degrees, with expertise in Operating Systems, Distributed Systems, and Software Engineering."
    },
    {
      patterns: [/faculty.*?cse/i, /cse.*?faculty/i, /professors.*?cse/i, /teachers.*?cse/i],
      answer: "Key CSE faculty members include: Dr. Anita Pal (HOD & Professor, Ph.D. IET Lucknow - Machine Learning), Dr. Devendra Agarwal (Dean Academics, Ph.D. - Operating Systems), Dr. Yusuf Perwej (Professor, Ph.D. - Cloud Computing, Cyber Security), Dr. Brijesh Pandey (Assoc. Dean, Ph.D. - Data Structures, Automata), Dr. Deepak Kumar Singh (Professor, Ph.D. - DBMS, Big Data), Dr. Nikhat Akhtar (Professor, Ph.D. - AI), and Mr. Gopal Chowdhury (Head of Data Science, M.Tech - Python & Deep Learning)."
    },
    {
      patterns: [/mba.*?faculty/i, /faculty.*?mba/i, /jyoti agarwal/i, /mba.*?hod/i],
      answer: "Dr. Jyoti Agarwal is Associate Professor & HOD of the MBA Department (Ph.D., Marketing Management). Prominent MBA faculty include Dr. Taru Gupta (Finance), Dr. Surendra Kumar (HRM), and Mr. Shadab Siddiqui (Business Analytics & International Business)."
    },
    {
      patterns: [/civil.*?faculty/i, /civil.*?hod/i, /raj kumar gupta/i],
      answer: "In Civil Engineering: Mr. Raj Kumar Gupta is HOD & Associate Professor (M.Tech - Structural Analysis), Dr. Manish Kumar Agarwal is Professor (Ph.D. - Geotechnical Engg), and Dr. Deepika Singh is Associate Professor (Ph.D. - Environmental Engg)."
    },
    {
      patterns: [/mechanical.*?faculty/i, /mechanical.*?hod/i, /shiv kumar tripathi/i],
      answer: "In Mechanical Engineering: Mr. Shiv Kumar Tripathi is Head of Department (M.Tech - Thermodynamics, Heat & Mass Transfer), Dr. Rati Saluja is Professor (Ph.D. - Manufacturing Science & CAD/CAM), and Mr. Ashish Kumar Srivastava is Assistant Professor (M.Tech - Fluid Mechanics)."
    },
    {
      patterns: [/placement/i, /package/i, /recruiters/i, /companies/i, /job/i],
      answer: "Placements at GITM are strong and active! The Training & Placement Cell (CRC) organizes campus recruitment drives with companies like TCS, Infosys, Wipro, Capgemini, HCL, Cognizant, Tech Mahindra, Paytm, and Byju's. Average packages range from ₹3.5 LPA to ₹4.5 LPA, with highest packages reaching ₹10+ LPA! 💼🚀"
    },
    {
      patterns: [/attendance/i, /75%/i],
      answer: "As per AKTU and college regulations, maintaining a minimum of 75% attendance in all lectures, tutorials, and practicals is mandatory to be eligible for semester examination hall tickets. ⏰📝"
    },
    {
      patterns: [/ragging/i],
      answer: "Goel Institute has a strict Zero-Tolerance Anti-Ragging Policy in accordance with Supreme Court and UGC/AICTE regulations. An active Anti-Ragging Committee and Flying Squad ensure complete campus safety for all freshmen. 🛡️👍"
    },
    {
      patterns: [/wifi/i, /internet/i],
      answer: "Yes, high-speed campus-wide Wi-Fi is available across classrooms, academic blocks, the library, and student hostels for all registered students. 📶"
    },
    {
      patterns: [/bus/i, /transport/i],
      answer: "Yes, college bus facility is available covering almost all routes across Lucknow (Charbagh, Alambagh, Gomti Nagar, Polytechnic, Munshipulia, Indira Nagar, Hazratganj, etc.). Bus fees range between ₹18,000 to ₹25,000 per year. 🚌"
    },
    {
      patterns: [/address/i, /location/i, /kahan hai/i, /reach/i],
      answer: "Goel Institute is located on Faizabad Road, Near Indira Canal, Anora Kala, Lucknow, Uttar Pradesh – 226028. It is conveniently situated on the Lucknow-Ayodhya National Highway. Helpline: +91-9044068697 / 98."
    },
    {
      patterns: [/director/i, /principal/i, /jainendra/i],
      answer: "Prof. (Dr.) Jainendra Singh Verma is the Principal/Director of Goel Institute of Technology and Management (GITM), Lucknow. The Dean of Academics is Dr. Devendra Agarwal."
    },
    {
      patterns: [/chairman/i, /mahesh kumar/i, /owner/i],
      answer: "Er. Mahesh Kumar Goel is the Chairman and Er. R.P. Goel is the Managing Director of the Goel Group of Institutions."
    },
    {
      patterns: [/aktu code/i, /code 360/i, /affiliation/i, /about gitm/i, /college kaisa/i],
      answer: "Goel Institute of Technology & Management (GITM), Lucknow is approved by AICTE New Delhi and affiliated with Dr. A.P.J. Abdul Kalam Technical University (AKTU, College Code: 360) and BTEUP for Diploma programs."
    },
    {
      patterns: [/courses/i, /branches/i, /subject/i],
      answer: "GITM offers B.Tech (CSE, AI & Machine Learning, Data Science, Civil, Mechanical, ECE, Electrical), B.Tech Lateral Entry, MBA (Dual Specialization), M.Tech, and Polytechnic Diploma in Engineering. Pharmacy (B.Pharm, D.Pharm) is also offered on campus under GIPS."
    },
    {
      patterns: [/admission/i, /apply/i, /eligibility/i, /cutoff/i],
      answer: "Admission to B.Tech is through AKTU UPTAC counselling based on JEE Main scores, or direct admission through the institutional merit quota for eligible candidates with 10+2 (PCM min 45% marks, 40% for SC/ST). MBA requires graduation with min 50% marks."
    },
    {
      patterns: [/scholarship/i, /samaj kalyan/i, /fee waiver/i],
      answer: "Eligible students are fully assisted to claim UP Government Post-Matric Scholarships (Samaj Kalyan Vibhag) for Gen/OBC/SC/ST/Minority categories for full or partial tuition fee reimbursement, along with Central NSP schemes."
    },
    {
      patterns: [/python|coding|programmer|dsa|data structure|web dev|react|node|javascript|leetcode|github|machine learning|data science/i],
      answer: "Bhai coding aur tech ka scene ekdum sorted hai! 🚀 Pehle Python ya C++ pakdo, roz 1-2 DSA questions LeetCode/GFG pe solve karo, 2 solid web/AI projects banao aur GitHub pe push karo. College ka Coding Club aur hackathons attend karo — placements me high package guaranteed hai! 💻🔥"
    },
    {
      patterns: [/pass kaise|study tip|exam prep|pyq|quantum|sessional|backlog|carry over|cop|grace/i],
      answer: "AKTU exams crack karne ka simple hack: 1. Previous 5-year PYQs (Quantum/class notes) chaan maaro — 70% questions repeat hote hain! 2. Clear headings, formulas aur block diagrams banao. 3. Sessional internal exams (30 marks) me score karo. All the best! 💯📚"
    },
    {
      patterns: [/sgpa|cgpa|percentage/i],
      answer: "AKTU me SGPA / CGPA se percentage nikalne ka official formula hai: Percentage (%) = (SGPA - 0.75) × 10. Example: Agar 8.0 SGPA hai toh (8.0 - 0.75) × 10 = 72.5% banega! 🎯"
    },
    {
      patterns: [/fest|goelutsav|cultural fest|event|events|fresher|farewell/i],
      answer: "Goel Institute me academics ke sath-sath maza bhi poora hai! Annual cultural fest 'GOELUTSAV' me music, dance, celebrity performances aur fashion shows hote hain. Sath hi technical hackathons, coding contests aur annual fresher/farewell parties bhi organize hoti hain! 🎉✨"
    },
    {
      patterns: [/sport|sports|cricket|football|basketball|volleyball|gym|spardha/i],
      answer: "Campus me expansive cricket pitch, football ground, basketball court, volleyball, indoor badminton aur table tennis facilities hain. Har saal inter-college sports meet 'SPARDHA' hoti hai aur fully equipped campus gym bhi available hai! 🏏🏆"
    },
    {
      patterns: [/club|clubs|coding club|robotics|nss/i],
      answer: "GITM me active student clubs hain: Coding & Algorithm Club, Robotics Wing, Cultural Club, Literary & Debate Society, aur National Service Scheme (NSS). Clubs join karke naye dost banao aur practical skills build karo! 🤖🚀"
    },
    {
      patterns: [/library|book bank|books|delnet/i],
      answer: "Central Library me 50,000+ reference books, IEEE/DELNET online research journals aur reading halls hain. Book Bank scheme ke under har student ko semester ki saari text books free issue ki jaati hain! 📖✨"
    },
    {
      patterns: [/bonafide|character certificate|migration|lost id|duplicate id/i],
      answer: "Bonafide ya Character Certificate ke liye Registrar Office me application do — 24 to 48 hours me verified certificate mil jata hai. ID card kho jane par Proctor office me nominal duplicate fee slip jama karke new ID mil jati hai! 📄"
    },
    {
      patterns: [/loan|installment|bank loan|vidya lakshmi/i],
      answer: "Financial help ke liye accounts office tuition fee ko 2 convenient installments me pay karne ki permission deta hai. Bank education loan ke liye official fee certificate aur bonafide letter provide kiya jata hai! 💳"
    },
    {
      patterns: [/stress|tension|demotivated|dar|fear|career advice/i],
      answer: "Bhai sun, dil se ek baat bata raha hu — kisi bhi college me ho, corporate world me sirf tumhari skills aur problem-solving matter karti hai. Roz 1 ghanta nayi skill seekho, dosto ke sath chill karo aur consistent raho. You got this! 👑🌟"
    },
    {
      patterns: [/^(hi|hii|hiii|hey|heyy|yo|wassup|hello|namaste|bro)\b/i],
      answer: "Yo! What's up? I'm your AI College Assistant for Goel Institute (GITM), Lucknow! Got questions about fees, courses, canteen, hostel, faculty, or placements? Ask away, I'm here to help! 🎓⚡"
    },
    {
      patterns: [/^(bye|cya|tata|alvida|good night|see ya)\b/i],
      answer: "Catch ya later! Don't forget that 75% attendance rule, have a great day! Hit me up anytime you need campus info! 🚀✨"
    },
    {
      patterns: [/^(thanks|thank you|ty|tysm|shukriya|mast)\b/i],
      answer: "Anytime! Always happy to help with anything regarding Goel Institute! Stay winning! 👑✨"
    }
  ];

  function isHinglishQuery(text) {
    const hinglishMarkers = ["hai", "kya", "kaise", "batao", "bhai", "yaar", "karo", "hoga", "mera", "mujhe", "kuch", "mast", "chill", "accha", "acchi", "sahi", "badhiya", "tension"];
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
    const trimmed = text.trim();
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

  // ---------------------------------------------------------------------
  // Clear chat
  // ---------------------------------------------------------------------

  clearChatBtn.addEventListener("click", () => {
    chatWindow.innerHTML = "";
    appendBotMessage(
      "Chat cleared! 🧹 Canteen, hostel, fees, exams ya placements se juda koi bhi sawal pooch sakte ho!"
    );
  });

  // ---------------------------------------------------------------------
  // Sidebar category buttons
  // ---------------------------------------------------------------------

  document.querySelectorAll(".nav-item").forEach((item) => {
    item.addEventListener("click", () => {
      document.querySelectorAll(".nav-item").forEach((i) => i.classList.remove("active"));
      item.classList.add("active");

      const category = item.getAttribute("data-category");
      if (category) {
        sendMessage(`Tell me about ${category}`);
      }
      if (window.innerWidth <= 820) {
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

  chatInput.focus();
})();
