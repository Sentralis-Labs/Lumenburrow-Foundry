# Contributing to Lumenburrow Foundry

[Community guidelines](CODE_OF_CONDUCT.md) · [Private security reports](SECURITY.md) · [Accessibility](ACCESSIBILITY.md)

Found a problem with an asset? [Open an issue](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/new/choose) with the asset ID or file link, the engine and version you used, and what you expected to happen. A screenshot helps with visual issues.

## Suggest a collection

Describe the scene you want to build and which pieces you need. For modular assets, include the dimensions or connection points that matter for your project.

## Name a collection

Choose a short, unique English title in title case. Name the actual subject and add a setting, function or format where useful. Examples include **Medieval Market Props**, **Fantasy Spell Icons** and **Meadow Path Tiles**. Avoid coined brands, company names and franchise references. Reviewers should check for misleading associations and confirm that the title fits the artwork.

- Choose a stable lowercase key derived from the subject for new collections. Keep existing keys, asset IDs, recipes, URLs and filenames permanent.
- Add the key and title to [the directory](collection_names.json). Use the title in the guide heading, provenance register, new previews and public descriptions.
- Link the collection in [the index](COLLECTIONS.md) under its title’s first letter, sorted alphabetically. Add the same preview and file links once in [the subject browser](BROWSE.md) under the closest subject and format, and update the linked count. Retain earlier heading anchors with HTML named anchors when changing a title.
- List each collection once in its [art style folder](styles/). Copy the subject browser row under the same subject, prefix each file path with `../../` and update the count in `styles/README.md`. Keep the original asset files in place.
- Use Classic for standard low-poly models, Pixel for pixel art, Cozy for the rounded style and Voxel for grid-built models. Use the guide’s art direction, not the subject alone. When the first pack in a planned style ships, replace its placeholder and move it into the active table with a preview.
- The hosted collection names check verifies directory coverage, title structure, index order, guide headings and compatibility with existing asset IDs and links. Reviewers decide whether a name is descriptive.

## Submit a change

Open a pull request with a short description of the change and how you checked it. Keep existing asset IDs stable. For artwork, include the editable source, a preview and a note about who created it.

Read the [licensing terms](LICENSING.md) before submitting. Include only material you have permission to share.
