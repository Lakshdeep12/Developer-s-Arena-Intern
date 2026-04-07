document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    const resultContainer = document.getElementById('result-container');
    const priceDisplay = document.getElementById('price-display');
    const btnText = document.querySelector('.btn-text');
    const btnIcon = document.querySelector('.btn-predict i');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        // Loading state
        const originalText = btnText.textContent;
        btnText.textContent = 'Processing Valuation...';
        btnIcon.className = 'fas fa-spinner fa-spin';
        form.classList.add('loading');

        const formData = new FormData(form);
        const data = Object.fromEntries(formData.entries());

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data),
            });

            const result = await response.json();

            if (response.ok) {
                // Success
                priceDisplay.textContent = result.formatted;
                resultContainer.classList.remove('hidden');
                
                // Smooth scroll to result
                resultContainer.scrollIntoView({ behavior: 'smooth', block: 'center' });
            } else {
                alert(`Error: ${result.error}`);
            }
        } catch (error) {
            console.error('Fetch error:', error);
            alert('An unexpected error occurred. Please try again.');
        } finally {
            // Restore button state
            btnText.textContent = originalText;
            btnIcon.className = 'fas fa-chevron-right';
            form.classList.remove('loading');
        }
    });

    // Add subtle hover effects to form groups
    const formGroups = document.querySelectorAll('.form-group');
    formGroups.forEach(group => {
        const input = group.querySelector('input, select');
        input.addEventListener('focus', () => {
            group.style.transform = 'translateX(5px)';
            group.style.transition = '0.3s';
        });
        input.addEventListener('blur', () => {
            group.style.transform = 'translateX(0)';
        });
    });
});
