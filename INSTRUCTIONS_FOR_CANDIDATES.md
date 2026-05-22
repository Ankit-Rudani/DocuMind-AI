# Instructions for Editing Candidate Information

To update the 5 candidate profiles that appear in the "About the Creators" section on the home page, follow these steps:

1. Open the file located at: `templates/home.html` (relative to the `DocuMindAI` folder).
2. Scroll down or search for the `<!-- About Section -->` which starts around line 243.
3. You will see 5 candidate blocks clearly marked with HTML comments like `<!-- Candidate 1 -->`, `<!-- Candidate 2 -->`, etc.
4. For each candidate, you can edit the following placeholders:
   - **Image**: Find the `<img src="https://via.placeholder.com/150" alt="...">` tag and replace the `src` attribute with the URL to the candidate's actual photo.
   - **Name**: Find the `<h3>Candidate X Name</h3>` tag and replace it with the candidate's name.
   - **Role**: Find the `<p class="text-primary mb-3">Role / Title</p>` tag and update it.
   - **Bio**: Find the `<p class="text-on-surface-variant text-sm mb-4">Short bio...</p>` tag and write a short description.
   - **LinkedIn/Link**: Update the `href="#"` in the anchor tag `<a href="#"...>` to the candidate's actual profile URL.

Save the file when you are done. The changes will automatically be reflected on the home page.
