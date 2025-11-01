let movies = [];

// Load JSON data created by Python
fetch("imdb_top250.json")
  .then(res => res.json())
  .then(data => {
    movies = data;
    displayAllMovies(data);
  })
  .catch(err => console.error("Error loading data:", err));

// Display all movies
function displayAllMovies(data) {
  const table = makeTable(data);
  document.getElementById("all-data").innerHTML = table;
}

// Create HTML table
function makeTable(data) {
  return `
    <table class="table table-striped">
      <thead><tr><th>Rank</th><th>Title</th><th>Year</th><th>Rating</th></tr></thead>
      <tbody>
        ${data.map(m => `
          <tr>
            <td>${m.Rank}</td>
            <td>${m.Title}</td>
            <td>${m.Year}</td>
            <td>${m.Rating}</td>
          </tr>`).join('')}
      </tbody>
    </table>`;
}

// Button: Latest Movies
function showLatest() {
  const latest = [...movies].sort((a, b) => b.Year - a.Year).slice(0, 10);
  document.getElementById("display-area").innerHTML = `<h3>🎬 Latest Movies</h3>${makeTable(latest)}`;
}

// Button: Top Ranking
function showTopRanking() {
  const top = [...movies].sort((a, b) => a.Rank - b.Rank).slice(0, 10);
  document.getElementById("display-area").innerHTML = `<h3>🏆 Top Ranking Movies</h3>${makeTable(top)}`;
}
