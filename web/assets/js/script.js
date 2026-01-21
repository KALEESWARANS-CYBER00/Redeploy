// Minimalistic typewriter effect for the hero terminal
const terminalBody = document.getElementById('typewriter');
const commands = [
    { text: '$ pip install redeploy', class: 'command' },
    { text: '[+] Installed redeploy v1.0.0', class: 'output' },
    { text: '$ redeploy setup portfolio', class: 'command' },
    { text: '--- Interactive Setup ---', class: 'output' },
    { text: '$ redeploy deploy portfolio', class: 'command' },
    { text: '[STEP 1/3] Updating repository...', class: 'output' },
    { text: '[STEP 2/3] Building: npm run build', class: 'output' },
    { text: '[STEP 3/3] Deploying: vercel --prod', class: 'output' },
    { text: '[✔] Portfolio Deployed Successfully!', class: 'output' }
];

let index = 0;

function typeNext() {
    if (index >= commands.length) return;

    const cmd = commands[index];
    const div = document.createElement('div');
    div.className = cmd.class;
    div.style.marginBottom = '0.5rem';

    if (cmd.class === 'output') {
        div.style.color = '#a6adc8';
        div.style.opacity = '0.8';
    }

    terminalBody.appendChild(div);

    let charIndex = 0;
    const interval = setInterval(() => {
        div.textContent += cmd.text[charIndex];
        charIndex++;
        if (charIndex === cmd.text.length) {
            clearInterval(interval);
            index++;
            setTimeout(typeNext, cmd.class === 'command' ? 800 : 300);
        }
    }, cmd.class === 'command' ? 40 : 10);
}

// Start animation only when hero is visible
document.addEventListener('DOMContentLoaded', () => {
    terminalBody.innerHTML = '';
    setTimeout(typeNext, 1200);
});
