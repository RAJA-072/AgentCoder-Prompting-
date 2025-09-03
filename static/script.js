document.getElementById('analyze-form').addEventListener('submit', async (event) => {
    event.preventDefault();

    const repoUrl = document.getElementById('repo-url').value;
    const role = document.getElementById('role').value;
    const resultElement = document.getElementById('result');

    resultElement.textContent = 'Analyzing...';

    try {
        const response = await fetch('/analyze', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ repo_url: repoUrl, role: role })
        });

        const data = await response.json();
        if (response.ok) {
            resultElement.textContent = data.response;
        } else {
            resultElement.textContent = `Error: ${data.error}`;
        }
    } catch (error) {
        resultElement.textContent = `Error: ${error.message}`;
    }
});
