from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter()


@router.get("/", response_class=HTMLResponse)
async def index():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>ocr4d - Homework Digitizer</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 20px;
            }

            .container {
                background: white;
                border-radius: 12px;
                box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
                max-width: 600px;
                width: 100%;
                padding: 40px;
            }

            h1 {
                color: #333;
                margin-bottom: 10px;
                font-size: 2em;
            }

            .subtitle {
                color: #666;
                margin-bottom: 30px;
                font-size: 0.95em;
            }

            .form-group {
                margin-bottom: 25px;
            }

            label {
                display: block;
                margin-bottom: 8px;
                color: #333;
                font-weight: 500;
            }

            input[type="text"],
            input[type="file"],
            select {
                width: 100%;
                padding: 12px;
                border: 2px solid #e0e0e0;
                border-radius: 6px;
                font-size: 1em;
                transition: border-color 0.3s;
            }

            input[type="text"]:focus,
            input[type="file"]:focus,
            select:focus {
                outline: none;
                border-color: #667eea;
            }

            .file-input-wrapper {
                position: relative;
                overflow: hidden;
                display: inline-block;
                width: 100%;
            }

            input[type="file"] {
                display: none;
            }

            .file-input-label {
                display: block;
                padding: 30px;
                border: 2px dashed #667eea;
                border-radius: 6px;
                text-align: center;
                cursor: pointer;
                background: #f8f9ff;
                transition: all 0.3s;
            }

            .file-input-label:hover {
                background: #f0f2ff;
                border-color: #764ba2;
            }

            .file-input-label.dragover {
                background: #e8ebff;
                border-color: #764ba2;
            }

            .file-list {
                margin-top: 15px;
                padding: 15px;
                background: #f8f9ff;
                border-radius: 6px;
                display: none;
            }

            .file-list.show {
                display: block;
            }

            .file-item {
                padding: 8px;
                background: white;
                border-radius: 4px;
                margin-bottom: 8px;
                display: flex;
                justify-content: space-between;
                align-items: center;
                font-size: 0.9em;
            }

            .file-item:last-child {
                margin-bottom: 0;
            }

            .remove-file {
                background: #ff6b6b;
                color: white;
                border: none;
                padding: 4px 10px;
                border-radius: 3px;
                cursor: pointer;
                font-size: 0.85em;
            }

            .remove-file:hover {
                background: #ff5252;
            }

            .checkbox-group {
                display: flex;
                align-items: center;
                gap: 10px;
            }

            input[type="checkbox"] {
                width: 20px;
                height: 20px;
                cursor: pointer;
            }

            .button-group {
                display: flex;
                gap: 10px;
                margin-top: 30px;
            }

            button {
                flex: 1;
                padding: 14px;
                border: none;
                border-radius: 6px;
                font-size: 1em;
                font-weight: 600;
                cursor: pointer;
                transition: all 0.3s;
            }

            .btn-submit {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
            }

            .btn-submit:hover:not(:disabled) {
                transform: translateY(-2px);
                box-shadow: 0 10px 20px rgba(102, 126, 234, 0.3);
            }

            .btn-submit:disabled {
                opacity: 0.6;
                cursor: not-allowed;
            }

            .btn-reset {
                background: #e0e0e0;
                color: #333;
            }

            .btn-reset:hover {
                background: #d0d0d0;
            }

            .alert {
                padding: 15px;
                border-radius: 6px;
                margin-bottom: 20px;
                display: none;
            }

            .alert.show {
                display: block;
            }

            .alert-success {
                background: #d4edda;
                color: #155724;
                border: 1px solid #c3e6cb;
            }

            .alert-error {
                background: #f8d7da;
                color: #721c24;
                border: 1px solid #f5c6cb;
            }

            .alert-info {
                background: #d1ecf1;
                color: #0c5460;
                border: 1px solid #bee5eb;
            }

            .spinner {
                display: inline-block;
                width: 16px;
                height: 16px;
                border: 3px solid rgba(255, 255, 255, 0.3);
                border-radius: 50%;
                border-top-color: white;
                animation: spin 1s linear infinite;
                margin-right: 10px;
            }

            @keyframes spin {
                to { transform: rotate(360deg); }
            }

            .progress-info {
                font-size: 0.9em;
                color: #666;
                margin-top: 10px;
                display: none;
            }

            .progress-info.show {
                display: block;
            }

            .download-link {
                display: inline-block;
                margin-top: 10px;
                padding: 10px 20px;
                background: #28a745;
                color: white;
                text-decoration: none;
                border-radius: 6px;
                transition: background 0.3s;
            }

            .download-link:hover {
                background: #218838;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>📚 ocr4d</h1>
            <p class="subtitle">Convert homework screenshots to editable Word documents</p>

            <div id="alert" class="alert"></div>

            <form id="uploadForm">
                <div class="form-group">
                    <label for="title">Homework Title *</label>
                    <input type="text" id="title" name="title" placeholder="e.g., Chapter 3 Exercises" required>
                </div>

                <div class="form-group">
                    <label for="subject">Subject (Optional)</label>
                    <select id="subject" name="subject">
                        <option value="">Select a subject...</option>
                        <option value="Math">Math</option>
                        <option value="English">English</option>
                        <option value="Science">Science</option>
                        <option value="History">History</option>
                        <option value="Geography">Geography</option>
                        <option value="Other">Other</option>
                    </select>
                </div>

                <div class="form-group">
                    <label>Upload Images *</label>
                    <div class="file-input-wrapper">
                        <label for="imageInput" class="file-input-label" id="dragDropZone">
                            <div>
                                <p style="font-size: 1.5em; margin-bottom: 10px;">📸</p>
                                <p><strong>Click to upload or drag and drop</strong></p>
                                <p style="font-size: 0.9em; color: #999; margin-top: 8px;">PNG, JPG, GIF, BMP (up to 10 files)</p>
                            </div>
                        </label>
                        <input type="file" id="imageInput" name="files" multiple accept="image/*">
                    </div>
                    <div id="fileList" class="file-list"></div>
                </div>

                <div class="form-group checkbox-group">
                    <input type="checkbox" id="pageBreaks" name="include_page_breaks" checked>
                    <label for="pageBreaks" style="margin-bottom: 0;">Add page breaks between sections</label>
                </div>

                <div class="button-group">
                    <button type="submit" class="btn-submit" id="submitBtn">
                        Process & Download
                    </button>
                    <button type="reset" class="btn-reset">Clear</button>
                </div>

                <div id="progressInfo" class="progress-info"></div>
            </form>
        </div>

        <script>
            let selectedFiles = [];

            const fileInput = document.getElementById('imageInput');
            const dragDropZone = document.getElementById('dragDropZone');
            const fileList = document.getElementById('fileList');
            const uploadForm = document.getElementById('uploadForm');
            const submitBtn = document.getElementById('submitBtn');
            const alert = document.getElementById('alert');
            const progressInfo = document.getElementById('progressInfo');

            // Drag and drop
            dragDropZone.addEventListener('dragover', (e) => {
                e.preventDefault();
                dragDropZone.classList.add('dragover');
            });

            dragDropZone.addEventListener('dragleave', () => {
                dragDropZone.classList.remove('dragover');
            });

            dragDropZone.addEventListener('drop', (e) => {
                e.preventDefault();
                dragDropZone.classList.remove('dragover');
                handleFiles(e.dataTransfer.files);
            });

            // File input change
            fileInput.addEventListener('change', (e) => {
                handleFiles(e.target.files);
            });

            function handleFiles(files) {
                selectedFiles = Array.from(files).filter(f => f.type.startsWith('image/'));
                if (selectedFiles.length > 10) {
                    selectedFiles = selectedFiles.slice(0, 10);
                    showAlert('Maximum 10 files allowed', 'info');
                }
                renderFileList();
            }

            function renderFileList() {
                if (selectedFiles.length === 0) {
                    fileList.classList.remove('show');
                    return;
                }

                fileList.innerHTML = selectedFiles.map((file, idx) => `
                    <div class="file-item">
                        <span>${file.name} (${(file.size / 1024).toFixed(1)} KB)</span>
                        <button type="button" class="remove-file" onclick="removeFile(${idx})">Remove</button>
                    </div>
                `).join('');
                fileList.classList.add('show');
            }

            function removeFile(idx) {
                selectedFiles.splice(idx, 1);
                renderFileList();
            }

            function showAlert(message, type = 'info') {
                alert.textContent = message;
                alert.className = `alert show alert-${type}`;
                setTimeout(() => alert.classList.remove('show'), 5000);
            }

            uploadForm.addEventListener('submit', async (e) => {
                e.preventDefault();

                const title = document.getElementById('title').value;
                const subject = document.getElementById('subject').value;
                const pageBreaks = document.getElementById('pageBreaks').checked;

                if (!title.trim()) {
                    showAlert('Please enter a homework title', 'error');
                    return;
                }

                if (selectedFiles.length === 0) {
                    showAlert('Please select at least one image', 'error');
                    return;
                }

                const formData = new FormData();
                selectedFiles.forEach(file => formData.append('files', file));
                formData.append('title', title);
                if (subject) formData.append('subject', subject);
                formData.append('include_page_breaks', pageBreaks);

                submitBtn.disabled = true;
                submitBtn.innerHTML = '<span class="spinner"></span>Processing...';
                progressInfo.classList.add('show');
                progressInfo.textContent = 'Uploading images and processing...';

                try {
                    const response = await fetch('/api/v1/homework/process', {
                        method: 'POST',
                        body: formData
                    });

                    if (!response.ok) {
                        const error = await response.json();
                        throw new Error(error.detail || 'Processing failed');
                    }

                    const result = await response.json();
                    progressInfo.textContent = `✓ Successfully processed ${result.pages_processed} pages`;

                    showAlert(`Document created! Ready to download.`, 'success');

                    // Auto-download
                    setTimeout(() => {
                        window.location.href = result.download_url;
                    }, 500);

                    // Reset form
                    setTimeout(() => {
                        uploadForm.reset();
                        selectedFiles = [];
                        renderFileList();
                        progressInfo.classList.remove('show');
                    }, 2000);

                } catch (error) {
                    showAlert(`Error: ${error.message}`, 'error');
                    progressInfo.classList.remove('show');
                } finally {
                    submitBtn.disabled = false;
                    submitBtn.innerHTML = 'Process & Download';
                }
            });
        </script>
    </body>
    </html>
    """
