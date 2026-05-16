// UA Validator Frontend JavaScript

const API_BASE = "http://localhost:8000/api";

// Script examples
const SCRIPT_EXAMPLES = {
    devanagari: "राम@नेपाल.नेपाल",
    arabic: "مثال@مثال.إختبار",
    chinese: "用户@例子.广告",
    cyrillic: "пример@пример.испытание",
    tamil: "பயனர்@உதாரணம்.இந்தியா"
};

// Test cases
const TEST_CASES = [
    // Valid emails
    { input: "राम@नेपाल.नेपाल", type: "email", expected: true, description: "Devanagari EAI email" },
    { input: "user@example.com", type: "email", expected: true, description: "ASCII email" },
    { input: "مثال@مثال.إختبار", type: "email", expected: true, description: "Arabic EAI email" },
    { input: "用户@例子.广告", type: "email", expected: true, description: "Chinese EAI email" },
    { input: "пример@пример.испытание", type: "email", expected: true, description: "Cyrillic EAI email" },
    { input: "sita.devi@क्यान.संगठन", type: "email", expected: true, description: "ASCII local + IDN domain" },
    { input: "user+tag@example.org", type: "email", expected: true, description: "Plus addressing" },
    
    // Invalid emails
    { input: "राम@@नेपाल.नेपाल", type: "email", expected: false, description: "Double @ symbol" },
    { input: "@नेपाल.नेपाल", type: "email", expected: false, description: "Empty local part" },
    { input: "रामनेपाल.नेपाल", type: "email", expected: false, description: "Missing @ symbol" },
    { input: "ram@", type: "email", expected: false, description: "Empty domain" },
    { input: "ram@नेपाल", type: "email", expected: false, description: "No TLD" },
    
    // Valid domains
    { input: "नेपाल.नेपाल", type: "domain", expected: true, description: "Devanagari IDN" },
    { input: "क्यान.संगठन", type: "domain", expected: true, description: "Nepal IDN domain" },
    { input: "example.com", type: "domain", expected: true, description: "ASCII domain" },
    { input: "مثال.إختبار", type: "domain", expected: true, description: "Arabic IDN" },
    { input: "例子.广告", type: "domain", expected: true, description: "Chinese IDN" },
    
    // Invalid domains
    { input: "नेपाल", type: "domain", expected: false, description: "No TLD" },
    { input: "-नेपाल.नेपाल", type: "domain", expected: false, description: "Starts with hyphen" },
    { input: "", type: "domain", expected: false, description: "Empty string" },
    { input: "a".repeat(64) + ".com", type: "domain", expected: false, description: "Label too long" }
];

// DOM Elements
const validationInput = document.getElementById('validationInput');
const validateBtn = document.getElementById('validateBtn');
const batchInput = document.getElementById('batchInput');
const validateBatchBtn = document.getElementById('validateBatchBtn');
const singleInputContainer = document.getElementById('singleInputContainer');
const batchInputContainer = document.getElementById('batchInputContainer');
const resultCard = document.getElementById('resultCard');
const batchResults = document.getElementById('batchResults');
const runTestsBtn = document.getElementById('runTestsBtn');
const modeBtns = document.querySelectorAll('.mode-btn');
const scriptChips = document.querySelectorAll('.script-chip');

// Current mode
let currentMode = 'email';

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    setupEventListeners();
});

function setupEventListeners() {
    // Mode toggle
    modeBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const mode = btn.dataset.mode;
            switchMode(mode);
        });
    });
    
    // Script chips
    scriptChips.forEach(chip => {
        chip.addEventListener('click', () => {
            const script = chip.dataset.script;
            validationInput.value = SCRIPT_EXAMPLES[script];
            validationInput.focus();
        });
    });
    
    // Validate button
    validateBtn.addEventListener('click', handleValidate);
    
    // Validate on Enter key
    validationInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            handleValidate();
        }
    });
    
    // Real-time validation (debounced)
    validationInput.addEventListener('input', debounce(handleRealtimeValidation, 400));
    
    // Batch validate button
    validateBatchBtn.addEventListener('click', handleBatchValidate);
    
    // Run tests button
    runTestsBtn.addEventListener('click', runAllTests);
}

function switchMode(mode) {
    currentMode = mode;
    
    // Update button states
    modeBtns.forEach(btn => {
        btn.classList.toggle('active', btn.dataset.mode === mode);
    });
    
    // Show/hide input containers
    if (mode === 'batch') {
        singleInputContainer.classList.add('hidden');
        batchInputContainer.classList.remove('hidden');
        resultCard.classList.add('hidden');
    } else {
        singleInputContainer.classList.remove('hidden');
        batchInputContainer.classList.add('hidden');
        batchResults.classList.add('hidden');
    }
}

function detectInputType(input) {
    return input.includes('@') ? 'email' : 'domain';
}

function debounce(fn, delay) {
    let timeoutId;
    return function (...args) {
        clearTimeout(timeoutId);
        timeoutId = setTimeout(() => fn.apply(this, args), delay);
    };
}

async function validateEmail(email) {
    const response = await fetch(`${API_BASE}/validate/email`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ email })
    });
    
    if (!response.ok) {
        throw new Error('API request failed');
    }
    
    return await response.json();
}

async function validateDomain(domain) {
    const response = await fetch(`${API_BASE}/validate/domain`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ domain })
    });
    
    if (!response.ok) {
        throw new Error('API request failed');
    }
    
    return await response.json();
}

async function validateBatch(inputs) {
    const response = await fetch(`${API_BASE}/validate/batch`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ inputs })
    });
    
    if (!response.ok) {
        throw new Error('API request failed');
    }
    
    return await response.json();
}

async function handleValidate() {
    const input = validationInput.value.trim();
    
    if (!input) {
        return;
    }
    
    // Auto-detect type or use current mode
    const type = currentMode === 'email' || currentMode === 'domain' ? currentMode : detectInputType(input);
    
    try {
        let result;
        if (type === 'email') {
            result = await validateEmail(input);
        } else {
            result = await validateDomain(input);
        }
        
        renderResult(result, type);
    } catch (error) {
        console.error('Validation error:', error);
        alert('Failed to validate. Make sure the API server is running on http://localhost:8000');
    }
}

async function handleRealtimeValidation() {
    const input = validationInput.value.trim();
    
    if (!input || input.length < 3) {
        return;
    }
    
    // Only validate if in single mode
    if (currentMode !== 'batch') {
        await handleValidate();
    }
}

function renderResult(data, type) {
    // Show result card
    resultCard.classList.remove('hidden');
    batchResults.classList.add('hidden');
    
    // Update icon and status
    const resultIcon = document.getElementById('resultIcon');
    const resultStatus = document.getElementById('resultStatus');
    
    if (data.valid) {
        resultIcon.textContent = '✅';
        resultStatus.textContent = `VALID ${type.toUpperCase()}`;
        resultStatus.className = 'result-status valid';
    } else {
        resultIcon.textContent = '❌';
        resultStatus.textContent = `INVALID ${type.toUpperCase()}`;
        resultStatus.className = 'result-status invalid';
    }
    
    // Update script info
    const resultScript = document.getElementById('resultScript');
    if (data.script) {
        const multilingual = data.script.is_multilingual ? ' (multilingual)' : '';
        resultScript.innerHTML = `
            <span class="script-emoji">${data.script.emoji}</span>
            <span class="script-name">${data.script.name}${multilingual}</span>
        `;
    }
    
    // Update result grid
    const resultGrid = document.getElementById('resultGrid');
    resultGrid.innerHTML = '';
    
    const fields = [
        { label: 'Input', value: data.input },
        { label: 'Normalized', value: data.normalized }
    ];
    
    if (type === 'email') {
        fields.push(
            { label: 'Local Part', value: data.local_part },
            { label: 'Domain', value: data.domain },
            { label: 'Punycode', value: data.punycode_domain, highlight: true }
        );
    } else {
        fields.push(
            { label: 'Unicode', value: data.unicode_form },
            { label: 'Punycode', value: data.punycode_form, highlight: true },
            { label: 'Labels', value: data.labels ? data.labels.join(', ') : '' }
        );
    }
    
    fields.push({ label: 'Standard', value: data.standard, highlight: true });
    
    fields.forEach(field => {
        if (field.value) {
            const label = document.createElement('div');
            label.className = 'result-label';
            label.textContent = field.label + ':';
            
            const value = document.createElement('div');
            value.className = field.highlight ? 'result-value highlight' : 'result-value';
            value.textContent = field.value;
            
            resultGrid.appendChild(label);
            resultGrid.appendChild(value);
        }
    });
    
    // Update error box
    const errorBox = document.getElementById('errorBox');
    const errorContent = document.getElementById('errorContent');
    
    if (!data.valid && data.error) {
        errorBox.classList.remove('hidden');
        errorContent.innerHTML = `
            <div><strong>EN:</strong> ${data.error.en}</div>
            <div><strong>NE:</strong> ${data.error.ne}</div>
        `;
    } else {
        errorBox.classList.add('hidden');
    }
    
    // Scroll to result
    resultCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

async function handleBatchValidate() {
    const inputText = batchInput.value.trim();
    
    if (!inputText) {
        return;
    }
    
    // Split by lines and filter empty
    const inputs = inputText.split('\n').map(line => line.trim()).filter(line => line);
    
    if (inputs.length === 0) {
        return;
    }
    
    try {
        const result = await validateBatch(inputs);
        renderBatchResults(result);
    } catch (error) {
        console.error('Batch validation error:', error);
        alert('Failed to validate. Make sure the API server is running on http://localhost:8000');
    }
}

function renderBatchResults(data) {
    // Show batch results
    batchResults.classList.remove('hidden');
    resultCard.classList.add('hidden');
    
    // Update summary
    const batchSummary = document.getElementById('batchSummary');
    batchSummary.innerHTML = `
        <strong>Total:</strong> ${data.total} | 
        <span style="color: var(--accent-green);">✅ Valid: ${data.valid_count}</span> | 
        <span style="color: var(--accent-red);">❌ Invalid: ${data.invalid_count}</span>
    `;
    
    // Update table
    const batchTableBody = document.getElementById('batchTableBody');
    batchTableBody.innerHTML = '';
    
    data.results.forEach((item, index) => {
        const row = document.createElement('tr');
        
        const statusIcon = item.valid ? '✅' : '❌';
        const statusColor = item.valid ? 'var(--accent-green)' : 'var(--accent-red)';
        
        let resultText = item.valid ? 'Valid' : 'Invalid';
        if (!item.valid && item.details.error) {
            resultText = item.details.error.en;
        }
        
        row.innerHTML = `
            <td style="font-size: 1.5rem;">${statusIcon}</td>
            <td style="text-transform: uppercase; font-weight: 600;">${item.type}</td>
            <td style="font-family: 'Courier New', monospace;">${item.input}</td>
            <td style="color: ${statusColor};">${resultText}</td>
        `;
        
        batchTableBody.appendChild(row);
    });
    
    // Scroll to results
    batchResults.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

async function runAllTests() {
    const testTableBody = document.getElementById('testTableBody');
    const testSummary = document.getElementById('testSummary');
    
    // Clear previous results
    testTableBody.innerHTML = '';
    testSummary.classList.add('hidden');
    
    // Disable button
    runTestsBtn.disabled = true;
    runTestsBtn.textContent = '⏳ Running tests...';
    
    let passed = 0;
    let failed = 0;
    
    // Run tests sequentially with delay
    for (let i = 0; i < TEST_CASES.length; i++) {
        const testCase = TEST_CASES[i];
        
        try {
            let result;
            if (testCase.type === 'email') {
                result = await validateEmail(testCase.input);
            } else {
                result = await validateDomain(testCase.input);
            }
            
            const actual = result.valid;
            const success = actual === testCase.expected;
            
            if (success) {
                passed++;
            } else {
                failed++;
            }
            
            // Create row
            const row = document.createElement('tr');
            row.style.animationDelay = `${i * 0.05}s`;
            
            const statusClass = success ? 'status-pass' : 'status-fail';
            const statusText = success ? '✅ PASS' : '❌ FAIL';
            
            const displayInput = testCase.input.length > 30 
                ? testCase.input.substring(0, 28) + '...' 
                : testCase.input;
            
            row.innerHTML = `
                <td>${i + 1}</td>
                <td style="font-family: 'Courier New', monospace;">${displayInput}</td>
                <td style="text-transform: uppercase;">${testCase.type}</td>
                <td>${testCase.expected ? 'VALID' : 'INVALID'}</td>
                <td>${actual ? 'VALID' : 'INVALID'}</td>
                <td class="${statusClass}">${statusText}</td>
            `;
            
            testTableBody.appendChild(row);
            
            // Small delay for animation
            await new Promise(resolve => setTimeout(resolve, 50));
            
        } catch (error) {
            console.error('Test error:', error);
            failed++;
            
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${i + 1}</td>
                <td>${testCase.input}</td>
                <td>${testCase.type}</td>
                <td>${testCase.expected ? 'VALID' : 'INVALID'}</td>
                <td>ERROR</td>
                <td class="status-fail">❌ ERROR</td>
            `;
            testTableBody.appendChild(row);
        }
    }
    
    // Show summary
    const total = TEST_CASES.length;
    const passRate = ((passed / total) * 100).toFixed(1);
    
    testSummary.classList.remove('hidden');
    testSummary.innerHTML = `
        <strong>Test Results:</strong> 
        <span style="color: var(--accent-green);">✅ ${passed} passed</span> | 
        <span style="color: var(--accent-red);">❌ ${failed} failed</span> | 
        <strong>Total: ${total}</strong> | 
        <strong>Pass Rate: ${passRate}%</strong>
    `;
    
    // Re-enable button
    runTestsBtn.disabled = false;
    runTestsBtn.textContent = '▶ Run All Tests';
}
