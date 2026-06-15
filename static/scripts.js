const searchInput =
document.getElementById("searchInput");

searchInput.addEventListener("keyup", async function () {

    const query = this.value;

    const response =
        await fetch(
            `/search?q=${encodeURIComponent(query)}`
        );

    const data =
        await response.json();

    const tableBody =
        document.getElementById("questionTable");

    tableBody.innerHTML = "";

    data.forEach(q => {

        tableBody.innerHTML += `
            <tr>
                <td>${q[0]}</td>
                <td>${q[1]}</td>
                <td>${q[2]}</td>
                <td>${q[3]}</td>
                <td>
                    <a href="/delete/${q[0]}">
                        Delete
                    </a>
                </td>
            </tr>
        `;

    });

});