// Enhanced file upload with drag and drop, display, and remove functionality
const fileInput = document.getElementById('resumes');
const fileLabel = document.querySelector('.file-input-label');
const selectedResumesList = document.getElementById('selected-resumes-list');
const form = document.querySelector('form');
const loadingIndicator = document.getElementById('loading-indicator');

let selectedFiles = new DataTransfer();

// Prevent default drag behaviors
['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
    fileLabel.addEventListener(eventName, preventDefaults, false);
});

function preventDefaults(e) {
    e.preventDefault();
    e.stopPropagation();
}

// Highlight drop area when dragging over
['dragenter', 'dragover'].forEach(eventName => {
    fileLabel.addEventListener(eventName, highlight, false);
});

// Unhighlight drop area when drag leaves or drops
['dragleave', 'drop'].forEach(eventName => {
    fileLabel.addEventListener(eventName, unhighlight, false);
});

function highlight() {
    fileLabel.classList.add('bg-primary', 'text-white');
}

function unhighlight() {
    fileLabel.classList.remove('bg-primary', 'text-white');
}

// Handle dropped files
fileLabel.addEventListener('drop', handleDrop, false);

function handleDrop(e) {
    const dt = e.dataTransfer;
    addFiles(dt.files);
}

// Handle files selected via input
fileInput.addEventListener('change', (e) => {
    addFiles(e.target.files);
});

function addFiles(files) {
    for (const file of files) {
        // Prevent duplicate files by name
        if (!Array.from(selectedFiles.files).some(existingFile => existingFile.name === file.name)) {
            selectedFiles.items.add(file);
        }
    }
    renderSelectedFiles();
    fileInput.files = selectedFiles.files; // Update the actual input's file list
}

function renderSelectedFiles() {
    selectedResumesList.innerHTML = ''; // Clear current list

    if (selectedFiles.files.length === 0) {
        const emptyItem = document.createElement('li');
        emptyItem.classList.add('list-group-item', 'text-muted');
        emptyItem.textContent = 'No resumes selected yet.';
        selectedResumesList.appendChild(emptyItem);
        return;
    }

    Array.from(selectedFiles.files).forEach((file, index) => {
        const listItem = document.createElement('li');
        listItem.classList.add('list-group-item');
        listItem.innerHTML = `
            <span class="file-name">${file.name}</span>
            <button type="button" class="remove-btn" data-index="${index}">
                <i class="fas fa-times-circle"></i>
            </button>
        `;
        selectedResumesList.appendChild(listItem);
    });

    // Add event listeners to new remove buttons
    document.querySelectorAll('.remove-btn').forEach(button => {
        button.addEventListener('click', function() {
            const indexToRemove = parseInt(this.dataset.index);
            removeFile(indexToRemove);
        });
    });
}

function removeFile(index) {
    const newDt = new DataTransfer();
    Array.from(selectedFiles.files).forEach((file, i) => {
        if (i !== index) {
            newDt.items.add(file);
        }
    });
    selectedFiles = newDt;
    fileInput.files = selectedFiles.files; // Update the actual input's file list
    renderSelectedFiles();
}

// Initial render in case of pre-selected files (though unlikely with this setup)
document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.fade-in').forEach((el, index) => {
        el.style.animationDelay = `${index * 0.2}s`;
    });
    renderSelectedFiles(); // Render any initially selected files
});

// Show loading indicator on form submission
form.addEventListener('submit', function() {
    loadingIndicator.style.display = 'flex';
});