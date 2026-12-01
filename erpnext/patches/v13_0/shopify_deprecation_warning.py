import click


def execute():
	click.secho(
		"Shopify Integration is moved to a separate app and will be removed from Zexton ERP in version-14.\n"
		"Please install the app to continue using the integration: https://support.zexton.com",
		fg="yellow",
	)
