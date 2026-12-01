import click


def execute():
	click.secho(
		"Hospitality domain is moved to a separate app and will be removed from Zexton ERP in version-14.\n"
		"When upgrading to Zexton ERP version-14, please install the app to continue using the Hospitality domain: https://support.zexton.com",
		fg="yellow",
	)
