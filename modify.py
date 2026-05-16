import sys

file_path = r'c:\FST\eclipse-jee-2025-06-R-win32-x86_64\eclipse\FST\ProptrackCRM\src\main\webapp\WEB-INF\views\side-panel.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Remove CDNs
content = content.replace(
    '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">\n',
    ''
)

content = content.replace(
    '    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">\n',
    ''
)

# Change font-family
content = content.replace(
    "font-family: 'Inter', sans-serif;",
    "font-family: system-ui, -apple-system, sans-serif;"
)

# Replace icons
content = content.replace('<i class="fas fa-map-marker-alt"></i>', '📍')
content = content.replace('<i class="fas fa-download"></i>', '⬇️')

# Modal Code
modal_code = '''
<!-- Universal Media Modal -->
<div id="mediaModal" class="modal" style="display:none; position:fixed; z-index:1000; left:0; top:0; width:100%; height:100%; background-color:rgba(0,0,0,0.8);">
  <span class="close-modal" onclick="closeModal()" style="position:absolute; top:15px; right:35px; color:#f1f1f1; font-size:40px; font-weight:bold; cursor:pointer;">&times;</span>

  <div id="modalBody" style="display:flex; justify-content:center; align-items:center; height:100%; width:100%;">
  </div>
</div>

<script>

function openImageModal(src) {
    const modal = document.getElementById("mediaModal");
    const modalBody = document.getElementById("modalBody");

    modalBody.innerHTML =
        `<img src="${src}" style="max-width:90%; max-height:90%; object-fit:contain;">`;

    modal.style.display = "block";
}

function openIframeModal(src) {
    const modal = document.getElementById("mediaModal");
    const modalBody = document.getElementById("modalBody");

    modalBody.innerHTML =
        `<iframe src="${src}"
                 style="width:80%; height:80vh; background:#fff; border:none; border-radius:8px;">
         </iframe>`;

    modal.style.display = "block";
}

function closeModal() {
    document.getElementById("mediaModal").style.display = "none";
    document.getElementById("modalBody").innerHTML = "";
}

window.onclick = function(event) {
    const modal = document.getElementById("mediaModal");

    if(event.target == modal) {
        closeModal();
    }
}

</script>
'''

# Insert modal before </body>
content = content.replace('</body>', modal_code + '\n</body>')

# Save updated file
with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Done!")