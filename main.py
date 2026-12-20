from opencode import OpencodeServer

with OpencodeServer(cwd=".") as server:
    with server.client() as client:

        session = client.session.create(
            title="My First Python Agent"
        )

        client.session.prompt(
            session.id,
            text="Hello! Introduce yourself."
        )

        client.session.wait(session.id)

        messages = client.message.list(session.id)

        for message in messages:
            print(message.type)