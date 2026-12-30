# memdrive for Google Antigravity

Save notes and project decisions to your personal Markdown drive. Find them later in a new Antigravity conversation or from another AI app connected to the same memdrive account.

## Connect your drive

1. With the [Antigravity CLI](https://antigravity.google/docs/plugins/#cli-shell-subcommands-agy-plugin) installed, run this command in your terminal.

   ```sh
   agy plugin install https://github.com/lambdadb/memdrive-plugins/tree/main/antigravity
   ```

2. Start a new Antigravity conversation. In the CLI, open `/plugin`, select **Installed**, expand **memdrive**, and select **Sign in**. In the Antigravity App, open **Plugins → Installed → memdrive** to sign in.
3. Sign in to memdrive and review the requested file access before approving. You'll need an invitation code if you're signing up for a memdrive account.

## Save and find a note

Try this prompt in Antigravity. If Antigravity asks for permission to use a memdrive tool, review the request.

> Create a new note in memdrive called Birch release plan. Save the exact sentence “Birch will roll out on Tuesday to three teams.” Open the saved file and quote the sentence back to me.

Start a new Antigravity conversation and try this prompt.

> Search memdrive for “Birch release plan”. Open the note, tell me how many teams are in the rollout, and show me the file path.

## What your connected apps can access

By default, your AI app uses memdrive when you ask it to. You can choose to set up long-term memory in apps that support it. With that setting, the app can look up context and save facts, preferences, decisions, and plans you share, without a separate save request each time.

Connected apps can read your drive and receive the file content they retrieve. Apps with write access can create, edit, move, and delete files. If you send a message to the memdrive team through an app, your other connected apps can read that message and any reply.

[Review your files](https://app.memdrive.app/console) or open [Connected AI](https://app.memdrive.app/console/connections) and select **Disconnect** next to the app. This revokes that app's access and leaves your files in memdrive. To remove the plugin from Antigravity, run `agy plugin uninstall memdrive`.

[Support](https://memdrive.app/support) · [Privacy](https://memdrive.app/privacy) · [Terms](https://memdrive.app/terms)
