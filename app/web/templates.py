"""
Web Templates Module

Contains HTML templates for the minimal web demo.
"""

INDEX_HTML = """
<!doctype html>
<html lang="en" data-theme="light">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>PostMultiplexer - Demo</title>
    <style>
      :root {
        --bg-primary: #f5f5f5;
        --bg-secondary: #ffffff;
        --bg-tertiary: #f9fafb;
        --text-primary: #333333;
        --text-secondary: #666666;
        --text-muted: #6b7280;
        --border-color: #e5e7eb;
        --accent-color: #2563eb;
        --accent-hover: #1d4ed8;
        --shadow: 0 2px 8px rgba(0,0,0,0.1);
        --header-bg: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      }
      
      [data-theme="dark"] {
        --bg-primary: #1a1a2e;
        --bg-secondary: #16213e;
        --bg-tertiary: #1f2937;
        --text-primary: #f3f4f6;
        --text-secondary: #d1d5db;
        --text-muted: #9ca3af;
        --border-color: #374151;
        --accent-color: #3b82f6;
        --accent-hover: #2563eb;
        --shadow: 0 2px 8px rgba(0,0,0,0.3);
        --header-bg: linear-gradient(135deg, #1e3a8a 0%, #581c87 100%);
      }
      
      * {
        box-sizing: border-box;
        transition: background-color 0.3s, color 0.3s, border-color 0.3s;
      }
      body {
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
        margin: 0;
        padding: 0;
        background: var(--bg-primary);
        color: var(--text-primary);
      }
      
      /* Top Header */
      .top-header {
        background: var(--header-bg);
        color: white;
        padding: 0;
        position: sticky;
        top: 0;
        z-index: 100;
        box-shadow: 0 2px 10px rgba(0,0,0,0.2);
      }
      .header-content {
        max-width: 1400px;
        margin: 0 auto;
        padding: 12px 20px;
        display: flex;
        justify-content: space-between;
        align-items: center;
      }
      .logo {
        display: flex;
        align-items: center;
        gap: 10px;
        font-size: 22px;
        font-weight: 700;
        text-decoration: none;
        color: white;
      }
      .logo-icon {
        font-size: 28px;
      }
      .header-nav {
        display: flex;
        align-items: center;
        gap: 20px;
      }
      .nav-link {
        color: rgba(255,255,255,0.85);
        text-decoration: none;
        font-size: 14px;
        font-weight: 500;
        padding: 6px 12px;
        border-radius: 6px;
        transition: all 0.2s;
      }
      .nav-link:hover {
        color: white;
        background: rgba(255,255,255,0.15);
      }
      
      /* Dark Mode Toggle */
      .theme-toggle {
        background: rgba(255,255,255,0.15);
        border: none;
        color: white;
        padding: 8px 12px;
        border-radius: 8px;
        cursor: pointer;
        display: flex;
        align-items: center;
        gap: 6px;
        font-size: 14px;
        font-weight: 500;
        transition: all 0.2s;
      }
      .theme-toggle:hover {
        background: rgba(255,255,255,0.25);
      }
      .theme-toggle .icon {
        font-size: 18px;
      }
      
      /* Main Content */
      .main-content {
        max-width: 1400px;
        margin: 0 auto;
        padding: 24px 20px;
      }
      .page-title {
        color: var(--accent-color);
        margin-bottom: 8px;
        font-size: 28px;
      }
      .subtitle {
        color: var(--text-secondary);
        margin-bottom: 24px;
      }
      .container {
        display: grid;
        grid-template-columns: 400px 1fr;
        gap: 24px;
      }
      @media (max-width: 900px) {
        .container {
          grid-template-columns: 1fr;
        }
        .header-nav .nav-link {
          display: none;
        }
      }
      .input-section, .output-section {
        background: var(--bg-secondary);
        padding: 24px;
        border-radius: 12px;
        box-shadow: var(--shadow);
        border: 1px solid var(--border-color);
      }
      .output-section {
        max-height: 85vh;
        overflow-y: auto;
      }
      label {
        display: block;
        font-weight: 600;
        margin-bottom: 6px;
        color: var(--text-primary);
      }
      input, textarea, select {
        width: 100%;
        padding: 10px 12px;
        border: 1px solid var(--border-color);
        border-radius: 8px;
        font-size: 14px;
        margin-bottom: 16px;
        background: var(--bg-tertiary);
        color: var(--text-primary);
      }
      input:focus, textarea:focus, select:focus {
        outline: none;
        border-color: var(--accent-color);
      }
      input::placeholder, textarea::placeholder {
        color: var(--text-muted);
      }
      textarea {
        min-height: 180px;
        resize: vertical;
      }
      button {
        background: var(--accent-color);
        color: white;
        border: none;
        padding: 12px 24px;
        border-radius: 8px;
        font-size: 16px;
        font-weight: 600;
        cursor: pointer;
        width: 100%;
      }
      button:hover {
        background: var(--accent-hover);
      }
      button:disabled {
        background: #93c5fd;
        cursor: not-allowed;
        opacity: 0.7;
      }
      .output-section h2 {
        margin-top: 0;
        color: var(--text-primary);
      }
      .platform-checkboxes {
        display: flex;
        flex-wrap: wrap;
        gap: 12px;
        margin-bottom: 16px;
      }
      .platform-checkbox {
        display: flex;
        align-items: center;
        gap: 6px;
      }
      .platform-checkbox input {
        width: auto;
        margin: 0;
        accent-color: var(--accent-color);
      }
      .platform-checkbox label {
        margin: 0;
        font-weight: normal;
        color: var(--text-primary);
      }
      .status {
        padding: 12px;
        border-radius: 8px;
        margin-bottom: 16px;
        display: none;
      }
      .status.loading {
        display: block;
        background: #dbeafe;
        color: #1e40af;
      }
      .status.error {
        display: block;
        background: #fee2e2;
        color: #b91c1c;
      }
      .status.success {
        display: block;
        background: #dcfce7;
        color: #166534;
      }
      .tips {
        font-size: 13px;
        color: var(--text-muted);
        margin-top: 8px;
      }
      
      /* Platform output cards */
      .platform-card {
        border: 1px solid var(--border-color);
        border-radius: 12px;
        margin-bottom: 20px;
        overflow: hidden;
        background: var(--bg-secondary);
      }
      .platform-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 12px 16px;
        font-weight: 600;
        font-size: 16px;
        display: flex;
        justify-content: space-between;
        align-items: center;
      }
      .platform-header.instagram { background: linear-gradient(135deg, #f09433 0%, #e6683c 25%, #dc2743 50%, #cc2366 75%, #bc1888 100%); }
      .platform-header.x_thread { background: #000; }
      .platform-header.linkedin { background: #0077b5; }
      .platform-header.youtube { background: #ff0000; }
      .platform-header.short_script { background: linear-gradient(135deg, #00f2ea 0%, #ff0050 100%); }
      .platform-header.thumbnail { background: #9333ea; }
      .platform-header.clips { background: #059669; }
      
      .copy-btn {
        background: rgba(255,255,255,0.2);
        border: none;
        color: white;
        padding: 6px 12px;
        border-radius: 6px;
        cursor: pointer;
        font-size: 12px;
        transition: background 0.2s;
        width: auto;
      }
      .copy-btn:hover {
        background: rgba(255,255,255,0.3);
      }
      .copy-btn.copied {
        background: rgba(255,255,255,0.4);
      }
      
      .platform-content {
        padding: 16px;
      }
      .content-section {
        margin-bottom: 16px;
      }
      .content-section:last-child {
        margin-bottom: 0;
      }
      .section-label {
        font-size: 12px;
        font-weight: 600;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 6px;
      }
      .section-content {
        background: var(--bg-tertiary);
        padding: 12px;
        border-radius: 8px;
        font-size: 14px;
        line-height: 1.6;
        white-space: pre-wrap;
        word-wrap: break-word;
        color: var(--text-primary);
      }
      .hashtags {
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
      }
      .hashtag {
        background: #e0e7ff;
        color: #3730a3;
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 12px;
      }
      [data-theme="dark"] .hashtag {
        background: #312e81;
        color: #c7d2fe;
      }
      .emoji-list {
        display: flex;
        gap: 8px;
        font-size: 20px;
      }
      .tweet-card {
        background: var(--bg-tertiary);
        border: 1px solid var(--border-color);
        border-radius: 8px;
        padding: 12px;
        margin-bottom: 10px;
      }
      .tweet-card:last-child {
        margin-bottom: 0;
      }
      .tweet-number {
        font-size: 11px;
        color: var(--text-muted);
        margin-bottom: 6px;
      }
      .tweet-text {
        font-size: 14px;
        line-height: 1.5;
        margin-bottom: 8px;
        color: var(--text-primary);
      }
      .tweet-meta {
        font-size: 11px;
        color: var(--text-muted);
      }
      .timestamp-row {
        display: flex;
        gap: 12px;
        padding: 8px 0;
        border-bottom: 1px solid var(--border-color);
      }
      .timestamp-row:last-child {
        border-bottom: none;
      }
      .timestamp-time {
        font-weight: 600;
        color: var(--accent-color);
        min-width: 50px;
      }
      .clip-card {
        background: var(--bg-tertiary);
        border-radius: 8px;
        padding: 12px;
        margin-bottom: 10px;
      }
      .clip-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 8px;
      }
      .clip-time {
        font-weight: 600;
        color: #059669;
      }
      .virality-badge {
        background: #fef3c7;
        color: #92400e;
        padding: 2px 8px;
        border-radius: 12px;
        font-size: 11px;
        font-weight: 600;
      }
      .thumbnail-variant {
        background: var(--bg-tertiary);
        border-radius: 8px;
        padding: 12px;
        margin-bottom: 10px;
      }
      .thumbnail-text {
        font-size: 18px;
        font-weight: 700;
        margin-bottom: 8px;
        color: var(--text-primary);
      }
      .script-line {
        display: flex;
        gap: 12px;
        padding: 6px 0;
        border-bottom: 1px solid var(--border-color);
        align-items: center;
        color: var(--text-primary);
      }
      .script-duration {
        font-size: 11px;
        color: var(--text-muted);
        min-width: 30px;
      }
      .script-pacing {
        font-size: 10px;
        padding: 2px 6px;
        border-radius: 4px;
        background: #e5e7eb;
      }
      .script-pacing.fast { background: #fee2e2; color: #b91c1c; }
      .script-pacing.slow { background: #dbeafe; color: #1e40af; }
      .script-pacing.pause { background: #fef3c7; color: #92400e; }
      
      .initial-message {
        text-align: center;
        padding: 60px 20px;
        color: var(--text-muted);
      }
      .initial-message h3 {
        color: var(--text-secondary);
        margin-bottom: 8px;
      }
    </style>
  </head>
  <body>
    <!-- Top Header -->
    <header class="top-header">
      <div class="header-content">
        <a href="/" class="logo">
          <span class="logo-icon">🚀</span>
          <span>PostMultiplexer</span>
        </a>
        <nav class="header-nav">
          <button class="theme-toggle" onclick="toggleTheme()">
            <span class="icon" id="theme-icon">🌙</span>
            <span id="theme-text">Dark</span>
          </button>
        </nav>
      </div>
    </header>
    
    <main class="main-content">
      <h1 class="page-title">✨ Content Generator</h1>
      <p class="subtitle">Transform long-form content into platform-optimized posts for creators</p>

      <div class="container">
        <div class="input-section">
          <label for="title">Title (optional)</label>
          <input id="title" placeholder="Video title, blog title, or topic" />

          <label for="content">Source Content *</label>
          <textarea id="content" placeholder="Paste your article, transcript, video script, or any long-form content here..."></textarea>
          <p class="tips">💡 Tip: The more detailed your content, the better the outputs!</p>

          <label for="tags">Tags (comma separated)</label>
          <input id="tags" placeholder="youtube, growth, creator tips" />

          <label for="tone">Tone</label>
          <select id="tone">
            <option value="conversational">Conversational</option>
            <option value="professional">Professional</option>
            <option value="casual">Casual</option>
            <option value="formal">Formal</option>
            <option value="humorous">Humorous</option>
          </select>

          <label>Platforms</label>
          <div class="platform-checkboxes">
            <div class="platform-checkbox">
              <input type="checkbox" id="p-instagram" value="instagram" checked />
              <label for="p-instagram">Instagram</label>
            </div>
            <div class="platform-checkbox">
              <input type="checkbox" id="p-x_thread" value="x_thread" checked />
              <label for="p-x_thread">X/Twitter</label>
            </div>
            <div class="platform-checkbox">
              <input type="checkbox" id="p-linkedin" value="linkedin" checked />
              <label for="p-linkedin">LinkedIn</label>
            </div>
            <div class="platform-checkbox">
              <input type="checkbox" id="p-youtube_description" value="youtube_description" />
              <label for="p-youtube_description">YouTube Desc</label>
            </div>
            <div class="platform-checkbox">
              <input type="checkbox" id="p-short_script" value="short_script" />
              <label for="p-short_script">Short Script</label>
            </div>
            <div class="platform-checkbox">
              <input type="checkbox" id="p-thumbnail" value="thumbnail" />
              <label for="p-thumbnail">Thumbnail</label>
            </div>
            <div class="platform-checkbox">
              <input type="checkbox" id="p-clips" value="clips" />
              <label for="p-clips">Clip Suggestions</label>
            </div>
          </div>

          <button id="generateBtn" onclick="generate()">✨ Generate Content</button>
        </div>

        <div class="output-section">
          <h2>Generated Output</h2>
          <div id="status" class="status"></div>
          <div id="output">
            <div class="initial-message">
              <h3>👈 Enter your content and click Generate</h3>
              <p>Your platform-optimized content will appear here</p>
            </div>
          </div>
        </div>
      </div>
    </main>

    <script>
      // Theme Toggle
      function toggleTheme() {
        const html = document.documentElement;
        const currentTheme = html.getAttribute('data-theme');
        const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
        html.setAttribute('data-theme', newTheme);
        localStorage.setItem('theme', newTheme);
        updateThemeButton(newTheme);
      }
      
      function updateThemeButton(theme) {
        const icon = document.getElementById('theme-icon');
        const text = document.getElementById('theme-text');
        if (theme === 'dark') {
          icon.textContent = '☀️';
          text.textContent = 'Light';
        } else {
          icon.textContent = '🌙';
          text.textContent = 'Dark';
        }
      }
      
      // Load saved theme on page load
      (function() {
        const savedTheme = localStorage.getItem('theme') || 'light';
        document.documentElement.setAttribute('data-theme', savedTheme);
        updateThemeButton(savedTheme);
      })();
    
      function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
      }
      
      function copyToClipboard(btn) {
        const text = btn.getAttribute('data-copy');
        navigator.clipboard.writeText(text).then(() => {
          const originalText = btn.textContent;
          btn.textContent = '✓ Copied!';
          btn.classList.add('copied');
          setTimeout(() => {
            btn.textContent = originalText;
            btn.classList.remove('copied');
          }, 2000);
        });
      }

      function renderInstagram(data) {
        const hashtags = (data.hashtags || []).map(h => '<span class="hashtag">' + escapeHtml(h.startsWith('#') ? h : '#' + h.replace(/\\s+/g, '')) + '</span>').join('');
        const emojis = (data.emoji_suggestions || []).join(' ');
        const caption = data.caption || 'No caption generated';
        
        let html = '<div class="platform-card">';
        html += '<div class="platform-header instagram"><span>📸 Instagram</span>';
        html += '<button class="copy-btn" data-copy="' + escapeHtml(caption) + '" onclick="copyToClipboard(this)">📋 Copy Caption</button>';
        html += '</div><div class="platform-content">';
        
        html += '<div class="content-section"><div class="section-label">Caption</div>';
        html += '<div class="section-content">' + escapeHtml(caption) + '</div></div>';
        
        if (data.cta) {
          html += '<div class="content-section"><div class="section-label">Call to Action</div>';
          html += '<div class="section-content">' + escapeHtml(data.cta) + '</div></div>';
        }
        
        html += '<div class="content-section"><div class="section-label">Hashtags (' + (data.hashtags || []).length + ')</div>';
        html += '<div class="hashtags">' + (hashtags || 'No hashtags') + '</div></div>';
        
        if (emojis) {
          html += '<div class="content-section"><div class="section-label">Suggested Emojis</div>';
          html += '<div class="emoji-list">' + emojis + '</div></div>';
        }
        
        if (data.notes) {
          html += '<div class="content-section"><div class="section-label">Notes</div>';
          html += '<div class="section-content" style="font-size: 12px; color: #6b7280;">' + escapeHtml(data.notes) + '</div></div>';
        }
        
        html += '</div></div>';
        return html;
      }

      function renderTwitterThread(data) {
        const tweets = data.tweets || [];
        let tweetsHtml = '';
        
        tweets.forEach((t, i) => {
          tweetsHtml += '<div class="tweet-card">';
          tweetsHtml += '<div class="tweet-number">Tweet ' + (i + 1) + ' of ' + tweets.length + '</div>';
          tweetsHtml += '<div class="tweet-text">' + escapeHtml(t.text || '') + '</div>';
          tweetsHtml += '<div class="tweet-meta">' + (t.character_count || 0) + ' characters' + (t.rationale ? ' • ' + escapeHtml(t.rationale) : '') + '</div>';
          tweetsHtml += '</div>';
        });
        
        const allTweetsText = tweets.map((t, i) => (i + 1) + '/ ' + t.text).join('\\n\\n');
        
        let html = '<div class="platform-card">';
        html += '<div class="platform-header x_thread"><span>🐦 X/Twitter Thread</span>';
        html += '<button class="copy-btn" data-copy="' + escapeHtml(allTweetsText) + '" onclick="copyToClipboard(this)">📋 Copy All</button>';
        html += '</div><div class="platform-content">';
        
        html += '<div class="content-section"><div class="section-label">' + (data.total_tweets || tweets.length || 0) + ' Tweets</div>';
        html += tweetsHtml + '</div>';
        
        if (data.thread_hashtags && data.thread_hashtags.length) {
          html += '<div class="content-section"><div class="section-label">Thread Hashtags</div>';
          html += '<div class="hashtags">' + data.thread_hashtags.map(h => '<span class="hashtag">' + escapeHtml(h.startsWith('#') ? h : '#' + h) + '</span>').join('') + '</div></div>';
        }
        
        html += '</div></div>';
        return html;
      }

      function renderLinkedIn(data) {
        const post = data.post || 'No post generated';
        
        let html = '<div class="platform-card">';
        html += '<div class="platform-header linkedin"><span>💼 LinkedIn</span>';
        html += '<button class="copy-btn" data-copy="' + escapeHtml(post) + '" onclick="copyToClipboard(this)">📋 Copy Post</button>';
        html += '</div><div class="platform-content">';
        
        if (data.hook) {
          html += '<div class="content-section"><div class="section-label">Hook</div>';
          html += '<div class="section-content" style="font-weight: 600;">' + escapeHtml(data.hook) + '</div></div>';
        }
        
        html += '<div class="content-section"><div class="section-label">Post' + (data.word_count ? ' (' + data.word_count + ' words)' : '') + '</div>';
        html += '<div class="section-content">' + escapeHtml(post) + '</div></div>';
        
        if (data.takeaway) {
          html += '<div class="content-section"><div class="section-label">Key Takeaway</div>';
          html += '<div class="section-content">' + escapeHtml(data.takeaway) + '</div></div>';
        }
        
        if (data.cta) {
          html += '<div class="content-section"><div class="section-label">Call to Action</div>';
          html += '<div class="section-content">' + escapeHtml(data.cta) + '</div></div>';
        }
        
        if (data.hashtags && data.hashtags.length) {
          html += '<div class="content-section"><div class="section-label">Hashtags</div>';
          html += '<div class="hashtags">' + data.hashtags.map(h => '<span class="hashtag">' + escapeHtml(h) + '</span>').join('') + '</div></div>';
        }
        
        html += '</div></div>';
        return html;
      }

      function renderYouTube(data) {
        const description = data.description || 'No description generated';
        
        let html = '<div class="platform-card">';
        html += '<div class="platform-header youtube"><span>▶️ YouTube Description</span>';
        html += '<button class="copy-btn" data-copy="' + escapeHtml(description) + '" onclick="copyToClipboard(this)">📋 Copy</button>';
        html += '</div><div class="platform-content">';
        
        html += '<div class="content-section"><div class="section-label">Description' + (data.word_count ? ' (' + data.word_count + ' words)' : '') + '</div>';
        html += '<div class="section-content">' + escapeHtml(description) + '</div></div>';
        
        if (data.timestamps && data.timestamps.length) {
          html += '<div class="content-section"><div class="section-label">Timestamps</div>';
          data.timestamps.forEach(t => {
            html += '<div class="timestamp-row"><span class="timestamp-time">' + escapeHtml(t.time) + '</span><span>' + escapeHtml(t.label) + '</span></div>';
          });
          html += '</div>';
        }
        
        if (data.seo_keywords && data.seo_keywords.length) {
          html += '<div class="content-section"><div class="section-label">SEO Keywords</div>';
          html += '<div class="hashtags">' + data.seo_keywords.map(k => '<span class="hashtag">' + escapeHtml(k) + '</span>').join('') + '</div></div>';
        }
        
        if (data.tags && data.tags.length) {
          html += '<div class="content-section"><div class="section-label">Tags</div>';
          html += '<div class="hashtags">' + data.tags.map(t => '<span class="hashtag">' + escapeHtml(t) + '</span>').join('') + '</div></div>';
        }
        
        html += '</div></div>';
        return html;
      }

      function renderShortScript(data) {
        const lines = data.script_lines || [];
        const scriptText = lines.map(l => l.text).join('\\n');
        
        let html = '<div class="platform-card">';
        html += '<div class="platform-header short_script"><span>🎬 Short-Form Script</span>';
        html += '<button class="copy-btn" data-copy="' + escapeHtml(scriptText) + '" onclick="copyToClipboard(this)">📋 Copy Script</button>';
        html += '</div><div class="platform-content">';
        
        if (data.hook) {
          html += '<div class="content-section"><div class="section-label">Hook (First 3 seconds)</div>';
          html += '<div class="section-content" style="font-weight: 600; font-size: 16px;">' + escapeHtml(data.hook) + '</div></div>';
        }
        
        html += '<div class="content-section"><div class="section-label">Script (' + (data.total_duration_seconds || 0) + ' seconds)</div>';
        lines.forEach(l => {
          const pacingClass = l.pacing === 'fast' ? 'fast' : (l.pacing === 'slow' ? 'slow' : (l.pacing === 'pause' ? 'pause' : ''));
          html += '<div class="script-line">';
          html += '<span class="script-duration">' + l.duration_seconds + 's</span>';
          html += '<span style="flex:1">' + escapeHtml(l.text) + '</span>';
          html += '<span class="script-pacing ' + pacingClass + '">' + escapeHtml(l.pacing) + '</span>';
          html += '</div>';
        });
        html += '</div>';
        
        if (data.on_screen_text && data.on_screen_text.length) {
          html += '<div class="content-section"><div class="section-label">On-Screen Text</div>';
          html += '<div class="hashtags">' + data.on_screen_text.map(t => '<span class="hashtag">' + escapeHtml(t) + '</span>').join('') + '</div></div>';
        }
        
        if (data.music_suggestion) {
          html += '<div class="content-section"><div class="section-label">Music Suggestion</div>';
          html += '<div class="section-content">🎵 ' + escapeHtml(data.music_suggestion) + '</div></div>';
        }
        
        html += '</div></div>';
        return html;
      }

      function renderThumbnail(data) {
        const variants = data.variants || [];
        
        let html = '<div class="platform-card">';
        html += '<div class="platform-header thumbnail"><span>🖼️ Thumbnail Ideas</span></div>';
        html += '<div class="platform-content">';
        
        html += '<div class="content-section"><div class="section-label">' + variants.length + ' Variants</div>';
        variants.forEach(v => {
          html += '<div class="thumbnail-variant">';
          html += '<div class="thumbnail-text">"' + escapeHtml(v.text) + '"</div>';
          html += '<div style="font-size: 13px; margin-bottom: 4px;"><strong>Design:</strong> ' + escapeHtml(v.design_direction) + '</div>';
          html += '<div style="font-size: 13px; margin-bottom: 4px;"><strong>Colors:</strong> ' + escapeHtml(v.color_scheme) + '</div>';
          html += '<div style="font-size: 13px;"><strong>Emotion:</strong> ' + escapeHtml(v.emotion) + '</div>';
          html += '</div>';
        });
        if (variants.length === 0) html += 'No variants generated';
        html += '</div></div></div>';
        
        return html;
      }

      function renderClips(data) {
        const clips = data.clips || [];
        
        let html = '<div class="platform-card">';
        html += '<div class="platform-header clips"><span>✂️ Clip Suggestions</span></div>';
        html += '<div class="platform-content">';
        
        html += '<div class="content-section"><div class="section-label">' + clips.length + ' Suggested Clips</div>';
        clips.forEach(c => {
          html += '<div class="clip-card">';
          html += '<div class="clip-header">';
          html += '<span class="clip-time">⏱️ ' + escapeHtml(c.start) + ' - ' + escapeHtml(c.end) + ' (' + c.duration_seconds + 's)</span>';
          html += '<span class="virality-badge">🔥 Virality: ' + c.virality_score + '/10</span>';
          html += '</div>';
          html += '<div style="font-weight: 600; margin-bottom: 6px;">' + escapeHtml(c.suggested_title) + '</div>';
          html += '<div style="font-size: 13px; color: #6b7280;">' + escapeHtml(c.reason) + '</div>';
          html += '</div>';
        });
        if (clips.length === 0) html += 'No clips suggested';
        html += '</div></div></div>';
        
        return html;
      }

      function renderOutput(data) {
        let html = '';
        
        if (data.outputs.instagram) {
          html += renderInstagram(data.outputs.instagram);
        }
        if (data.outputs.x_thread) {
          html += renderTwitterThread(data.outputs.x_thread);
        }
        if (data.outputs.linkedin) {
          html += renderLinkedIn(data.outputs.linkedin);
        }
        if (data.outputs.youtube_description) {
          html += renderYouTube(data.outputs.youtube_description);
        }
        if (data.outputs.short_script) {
          html += renderShortScript(data.outputs.short_script);
        }
        if (data.outputs.thumbnail) {
          html += renderThumbnail(data.outputs.thumbnail);
        }
        if (data.outputs.clips) {
          html += renderClips(data.outputs.clips);
        }
        
        // Show errors if any
        if (data.errors && Object.keys(data.errors).length > 0) {
          html += '<div class="platform-card" style="border-color: #fca5a5;">';
          html += '<div class="platform-header" style="background: #dc2626;"><span>⚠️ Errors</span></div>';
          html += '<div class="platform-content">';
          Object.entries(data.errors).forEach(([k, v]) => {
            html += '<div class="content-section"><div class="section-label">' + escapeHtml(k) + '</div>';
            html += '<div class="section-content" style="color: #b91c1c; font-size: 12px;">' + escapeHtml(v) + '</div></div>';
          });
          html += '</div></div>';
        }
        
        return html || '<div class="initial-message"><h3>No output generated</h3></div>';
      }

      async function generate() {
        const btn = document.getElementById('generateBtn');
        const status = document.getElementById('status');
        const output = document.getElementById('output');
        
        const content = document.getElementById('content').value.trim();
        if (!content) {
          status.className = 'status error';
          status.textContent = '⚠️ Please enter some content to repurpose';
          return;
        }

        const title = document.getElementById('title').value.trim();
        const tags = document.getElementById('tags').value
          .split(',')
          .map(s => s.trim())
          .filter(Boolean);
        const tone = document.getElementById('tone').value;
        
        const platforms = [];
        document.querySelectorAll('.platform-checkbox input:checked').forEach(cb => {
          platforms.push(cb.value);
        });

        if (platforms.length === 0) {
          status.className = 'status error';
          status.textContent = '⚠️ Please select at least one platform';
          return;
        }

        const payload = {
          content,
          title: title || null,
          tags,
          tone,
          language: 'English',
          platforms
        };

        btn.disabled = true;
        btn.textContent = '⏳ Generating...';
        status.className = 'status loading';
        status.textContent = '🔄 Processing your content with AI... This may take 10-30 seconds.';
        output.innerHTML = '<div class="initial-message"><h3>⏳ Generating...</h3><p>Please wait while AI creates your content</p></div>';

        try {
          const response = await fetch('/api/repurpose', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
          });

          const data = await response.json();

          if (!response.ok) {
            throw new Error(data.detail || 'Request failed');
          }

          status.className = 'status success';
          status.textContent = '✅ Successfully generated content for ' + (data.platforms_completed ? data.platforms_completed.length : 0) + ' platform(s)';
          output.innerHTML = renderOutput(data);
        } catch (error) {
          status.className = 'status error';
          status.textContent = '❌ Error: ' + error.message;
          output.innerHTML = '<div class="initial-message"><h3>❌ Error occurred</h3><p>Check your API keys and try again</p></div>';
        } finally {
          btn.disabled = false;
          btn.textContent = '✨ Generate Content';
        }
      }

      // Allow Ctrl+Enter to submit
      document.getElementById('content').addEventListener('keydown', function(e) {
        if (e.ctrlKey && e.key === 'Enter') {
          generate();
        }
      });
    </script>
  </body>
</html>
"""
