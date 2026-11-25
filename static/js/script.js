async function debugCode() {

    const code = document.getElementById("code").value;
    const language = document.getElementById("language").value;

    const button = document.getElementById("debugButton");
    const loading = document.getElementById("loading");
    const resultSection = document.getElementById("resultSection");
    const result = document.getElementById("result");

    if (!code.trim()) {
        alert("Please enter your code first!");
        return;
    }

    button.disabled = true;
    button.textContent = "Analyzing...";
    loading.classList.remove("hidden");
    resultSection.classList.add("hidden");

    try {

        const response = await fetch("/debug", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                code: code,
                language: language
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        // Convert Markdown into formatted HTML
        const formattedHTML = marked.parse(data.result);

        // Sanitize HTML before displaying it
        result.innerHTML = DOMPurify.sanitize(formattedHTML);

        // Apply syntax highlighting
        result.querySelectorAll("pre code").forEach((block) => {

            hljs.highlightElement(block);

            // Create code block wrapper
            const wrapper = document.createElement("div");
            wrapper.className = "code-block-wrapper";

            block.parentNode.parentNode.insertBefore(
                wrapper,
                block.parentNode
            );

            wrapper.appendChild(block.parentNode);

            // Create copy button
            const copyButton = document.createElement("button");
            copyButton.className = "copy-code-btn";
            copyButton.textContent = "Copy Code";

            copyButton.addEventListener("click", async () => {

                try {
                    await navigator.clipboard.writeText(block.textContent);

                    copyButton.textContent = "Copied!";

                    setTimeout(() => {
                        copyButton.textContent = "Copy Code";
                    }, 2000);

                } catch (error) {
                    copyButton.textContent = "Copy failed";
                }

            });

            wrapper.appendChild(copyButton);

        });

        resultSection.classList.remove("hidden");

    } catch (error) {

        result.innerHTML = "";

        const errorMessage = document.createElement("p");
        errorMessage.textContent = "Unable to analyze code: " + error.message;

        result.appendChild(errorMessage);
        resultSection.classList.remove("hidden");

    } finally {

        button.disabled = false;
        button.textContent = "⚡ Analyze My Code";
        loading.classList.add("hidden");

    }
}