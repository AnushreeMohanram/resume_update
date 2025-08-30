// Global variables
let currentStep = 1;
let uploadedResumeContent = '';
let generatedPdfPath = '';

// DOM elements
const uploadArea = document.getElementById('uploadArea');
const resumeFile = document.getElementById('resumeFile');
const fileInfo = document.getElementById('fileInfo');
const fileName = document.getElementById('fileName');
const jobDescriptionSection = document.getElementById('jobDescriptionSection');
const resultsSection = document.getElementById('resultsSection');
const errorAlert = document.getElementById('errorAlert');
const errorMessage = document.getElementById('errorMessage');

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    console.log('DOM loaded, setting up file handlers...');
    setupDragAndDrop();
    setupFileInput();
});

// Setup drag and drop functionality
function setupDragAndDrop() {
    console.log('Setting up drag and drop...');
    if (uploadArea) {
        uploadArea.addEventListener('dragover', function(e) {
            e.preventDefault();
            uploadArea.classList.add('dragover');
        });

        uploadArea.addEventListener('dragleave', function(e) {
            e.preventDefault();
            uploadArea.classList.remove('dragover');
        });

        uploadArea.addEventListener('drop', function(e) {
            e.preventDefault();
            uploadArea.classList.remove('dragover');
            
            const files = e.dataTransfer.files;
            console.log('Files dropped:', files);
            if (files.length > 0) {
                handleFile(files[0]);
            }
        });

        uploadArea.addEventListener('click', function() {
            console.log('Upload area clicked');
            if (resumeFile) {
                resumeFile.click();
            }
        });
    } else {
        console.error('uploadArea element not found!');
    }
}

// Setup file input
function setupFileInput() {
    console.log('Setting up file input...');
    if (resumeFile) {
        resumeFile.addEventListener('change', function(e) {
            console.log('File input changed:', e.target.files);
            if (e.target.files.length > 0) {
                handleFile(e.target.files[0]);
            }
        });
    } else {
        console.error('resumeFile element not found!');
    }
}

// Handle file upload
function handleFile(file) {
    console.log('File selected:', file.name, 'Type:', file.type, 'Size:', file.size);
    
    if (!file.type.includes('pdf')) {
        showError('Please upload a PDF file.');
        return;
    }

    if (file.size > 16 * 1024 * 1024) { // 16MB limit
        showError('File size must be less than 16MB.');
        return;
    }

    uploadFile(file);
}

// Upload file to server
function uploadFile(file) {
    const formData = new FormData();
    formData.append('resume', file);

    // Show loading state
    uploadArea.innerHTML = `
        <div class="text-center">
            <div class="spinner-border text-primary" role="status">
                <span class="visually-hidden">Loading...</span>
            </div>
            <p class="mt-3">Uploading and processing resume...</p>
        </div>
    `;

    console.log('Uploading file:', file.name, 'Size:', file.size);

    fetch('/upload', {
        method: 'POST',
        body: formData
    })
    .then(response => {
        console.log('Response status:', response.status);
        return response.json();
    })
    .then(data => {
        console.log('Response data:', data);
        if (data.success) {
            uploadedResumeContent = data.resume_content;
            showFileInfo(file.name);
            nextStep();
        } else {
            showError(data.error || 'Error uploading file.');
            resetUploadArea();
        }
    })
    .catch(error => {
        console.error('Upload error:', error);
        showError('Network error. Please try again.');
        resetUploadArea();
    });
}

// Show file info
function showFileInfo(name) {
    fileName.textContent = name;
    fileInfo.style.display = 'block';
}

// Reset upload area
function resetUploadArea() {
    uploadArea.innerHTML = `
        <div class="upload-content">
            <i class="fas fa-cloud-upload-alt fa-3x text-primary mb-3"></i>
            <h5>Drag & Drop your PDF resume here</h5>
            <p class="text-muted">or click to browse files</p>
            <input type="file" id="resumeFile" accept=".pdf" class="file-input" hidden>
            <button class="btn btn-primary" onclick="document.getElementById('resumeFile').click()">
                <i class="fas fa-folder-open me-2"></i>Choose File
            </button>
        </div>
    `;
    setupFileInput();
}

// Process resume with job description
function processResume() {
    const jobDescription = document.getElementById('jobDescription').value.trim();
    
    if (!jobDescription) {
        showError('Please enter a job description.');
        return;
    }

    if (!uploadedResumeContent) {
        showError('Please upload a resume first.');
        return;
    }

    // Show results section with loading
    nextStep();
    document.getElementById('loadingSpinner').style.display = 'block';
    document.getElementById('resultsContent').style.display = 'none';

    // Send request to update resume
    fetch('/update-resume', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            resume_content: uploadedResumeContent,
            job_description: jobDescription
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showResults(data.updated_content, data.pdf_path);
        } else {
            showError(data.error || 'Error updating resume.');
        }
    })
    .catch(error => {
        showError('Network error. Please try again.');
    });
}

// Show results
function showResults(updatedContent, pdfPath) {
    generatedPdfPath = pdfPath;
    
    document.getElementById('loadingSpinner').style.display = 'none';
    document.getElementById('resultsContent').style.display = 'block';
    
    // Display updated resume content
    const preview = document.getElementById('resumePreview');
    preview.textContent = updatedContent;
    
    // Add animation
    document.getElementById('resultsContent').classList.add('fade-in');
}

// Download resume
function downloadResume() {
    if (generatedPdfPath) {
        window.open(`/download/${generatedPdfPath}`, '_blank');
    } else {
        showError('No resume available for download.');
    }
}

// Navigation functions
function nextStep() {
    if (currentStep < 3) {
        currentStep++;
        updateStepDisplay();
    }
}

function previousStep() {
    if (currentStep > 1) {
        currentStep--;
        updateStepDisplay();
    }
}

function updateStepDisplay() {
    // Update progress steps
    document.querySelectorAll('.step').forEach((step, index) => {
        step.classList.remove('active', 'completed');
        if (index + 1 < currentStep) {
            step.classList.add('completed');
        } else if (index + 1 === currentStep) {
            step.classList.add('active');
        }
    });

    // Show/hide sections
    document.getElementById('uploadSection').style.display = currentStep === 1 ? 'block' : 'none';
    document.getElementById('jobDescriptionSection').style.display = currentStep === 2 ? 'block' : 'none';
    document.getElementById('resultsSection').style.display = currentStep === 3 ? 'block' : 'none';

    // Add animations
    if (currentStep === 2) {
        jobDescriptionSection.classList.add('slide-in');
    } else if (currentStep === 3) {
        resultsSection.classList.add('slide-in');
    }
}

// Start over
function startOver() {
    currentStep = 1;
    uploadedResumeContent = '';
    generatedPdfPath = '';
    
    // Reset form
    document.getElementById('jobDescription').value = '';
    document.getElementById('resumeFile').value = '';
    
    // Reset UI
    fileInfo.style.display = 'none';
    document.getElementById('loadingSpinner').style.display = 'block';
    document.getElementById('resultsContent').style.display = 'none';
    
    // Reset upload area
    resetUploadArea();
    
    // Update display
    updateStepDisplay();
    
    // Hide any errors
    hideError();
}

// Error handling
function showError(message) {
    errorMessage.textContent = message;
    errorAlert.style.display = 'block';
    errorAlert.scrollIntoView({ behavior: 'smooth' });
}

function hideError() {
    errorAlert.style.display = 'none';
}

// Upload selected file function
function uploadSelectedFile() {
    console.log('Upload selected file called');
    if (resumeFile && resumeFile.files.length > 0) {
        console.log('File selected:', resumeFile.files[0]);
        handleFile(resumeFile.files[0]);
    } else {
        showError('Please select a PDF file first.');
    }
}

// Test upload function
function testUpload() {
    console.log('Testing upload functionality...');
    console.log('resumeFile element:', resumeFile);
    console.log('uploadArea element:', uploadArea);
    
    // Create a test file
    const testContent = 'Test resume content';
    const testFile = new File([testContent], 'test_resume.pdf', { type: 'application/pdf' });
    
    console.log('Created test file:', testFile);
    handleFile(testFile);
}

// Utility functions
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}
