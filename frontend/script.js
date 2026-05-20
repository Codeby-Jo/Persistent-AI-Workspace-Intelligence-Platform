const BASE_URL = "http://127.0.0.1:8001";


//////////////////////////////////////////////////////
// UPDATE WORKSPACE
//////////////////////////////////////////////////////

async function updateWorkspace() {

    const activityInput =
    document.getElementById("activityInput");

    const activity =
    activityInput.value;

    if (!activity) {

        alert("Please enter workspace activity");

        return;
    }

    try {

        const response = await fetch(

            `${BASE_URL}/add-activity`,

            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    activity
                })
            }
        );

        const data = await response.json();

        const feed =
        document.getElementById("activityFeed");

        //////////////////////////////////////////////////////
        // LIVE TIMESTAMP
        //////////////////////////////////////////////////////

        const time =
        new Date().toLocaleTimeString();

        //////////////////////////////////////////////////////
        // LIVE FEED MESSAGE
        //////////////////////////////////////////////////////

        feed.innerHTML = `

            <div class="feed-card">

                <div class="feed-top">

                    <span class="live-dot"></span>

                    <span class="feed-time">
                        ${time}
                    </span>

                </div>

                <div class="feed-message">
                    ${activity}
                </div>

            </div>

        ` + feed.innerHTML;

        //////////////////////////////////////////////////////
        // ALERTS
        //////////////////////////////////////////////////////

        if (
            data.result.alerts &&
            data.result.alerts.length > 0
        ) {

            data.result.alerts.forEach(alert => {

                feed.innerHTML = `

                    <div class="alert-card">
                        ${alert}
                    </div>

                ` + feed.innerHTML;
            });
        }

        //////////////////////////////////////////////////////
        // DEPENDENCIES
        //////////////////////////////////////////////////////

        if (
            data.result.dependencies &&
            data.result.dependencies.length > 0
        ) {

            data.result.dependencies.forEach(dep => {

                feed.innerHTML = `

                    <div class="dependency-card">

                        🔗 ${dep}

                    </div>

                ` + feed.innerHTML;
            });
        }

        activityInput.value = "";

    }

    catch (error) {

        console.log(error);

        alert(
            "Workspace Intelligence Engine Failed"
        );
    }
}


//////////////////////////////////////////////////////
// ASK AI
//////////////////////////////////////////////////////

async function askAI() {

    const question =
    document.getElementById("questionInput").value;

    if (!question) {

        alert("Please ask AI something");

        return;
    }

    const output =
    document.getElementById("aiResponse");

    output.innerHTML = `

        <div class="thinking-card">
            🧠 AI analyzing organizational intelligence...
        </div>

    `;

    try {

        const response = await fetch(

            `${BASE_URL}/ask-ai`,

            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    question
                })
            }
        );

        const data = await response.json();

        output.innerHTML = `

            <div class="ai-card">

                <div class="ai-header">

                    🧠 Workspace Intelligence Report

                </div>

                <div class="ai-body">

                    ${data.answer.replace(/\n/g, "<br>")}

                </div>

            </div>

        `;

    }

    catch (error) {

        console.log(error);

        output.innerHTML = `

            <div class="alert-card">

                ❌ AI Workspace Assistant Failed

            </div>

        `;
    }
}


//////////////////////////////////////////////////////
// LOAD ORGANIZATION CONTEXT
//////////////////////////////////////////////////////

async function loadWorkspaceContext() {

    const output =
    document.getElementById("contextOutput");

    output.innerHTML = `

        <div class="thinking-card">
            📡 Synchronizing workspace memory...
        </div>

    `;

    try {

        const response = await fetch(
            `${BASE_URL}/workspace-context`
        );

        const data = await response.json();

        output.innerHTML = `

            <div class="context-card">

                <div class="context-header">

                    🏢 Organization Intelligence Stream

                </div>

                <div class="context-body">

                    ${data.context.replace(/\n/g, "<br>")}

                </div>

            </div>

        `;

    }

    catch (error) {

        console.log(error);

        output.innerHTML = `

            <div class="alert-card">

                ❌ Organization Context Failed

            </div>

        `;
    }
}


//////////////////////////////////////////////////////
// AUTO LOAD CONTEXT
//////////////////////////////////////////////////////

window.onload = () => {

    loadWorkspaceContext();
};