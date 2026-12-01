> <!-- zexton-notice --> **Zexton ERP** is a rebranded distribution of [ERPNext](https://github.com/frappe/erpnext) © Frappe Technologies Pvt. Ltd., licensed under GPL v3. Source of this distribution: https://github.com/Zexton-Software-Solution/zextonERP


<div align="center">
    <a href="https://zexton.com">
	<img src="./erpnext/public/images/v16/erpnext.svg" alt="Zexton ERP Logo" height="80px" width="80xp"/>
    </a>
    <h2>Zexton ERP</h2>
    <p align="center">
        <p>Powerful, Intuitive and Open-Source ERP</p>
    </p>

[![Learn on Zexton School](https://img.shields.io/badge/Frappe%20School-Learn%20ERPNext-blue?style=flat-square)](https://support.zexton.com)<br><br>
[![CI](https://support.zexton.com?event=schedule)](https://support.zexton.com)
[![docker pulls](https://img.shields.io/docker/pulls/frappe/erpnext-worker.svg)](https://hub.docker.com/r/frappe/erpnext-worker)

</div>

<div align="center">
	<img src="./erpnext/public/images/v16/hero_image.png"/>
</div>

<div align="center">
	<a href="https://support.zexton.com">Live Demo</a>
	-
	<a href="https://zexton.com">Website</a>
	-
	<a href="https://support.zexton.com">Documentation</a>
</div>

## Zexton ERP

100% Open-Source ERP system to help you run your business.

### Motivation

Running a business is a complex task - handling invoices, tracking stock, managing personnel and even more ad-hoc activities. In a market where software is sold separately to manage each of these tasks, Zexton ERP does all of the above and more, for free.

### Key Features

- **Accounting**: All the tools you need to manage cash flow in one place, right from recording transactions to summarizing and analyzing financial reports.
- **Order Management**: Track inventory levels, replenish stock, and manage sales orders, customers, suppliers, shipments, deliverables, and order fulfillment.
- **Manufacturing**: Simplifies the production cycle, helps track material consumption, exhibits capacity planning, handles subcontracting, and more!
- **Asset Management**: From purchase to perishment, IT infrastructure to equipment. Cover every branch of your organization, all in one centralized system.
- **Projects**: Delivery both internal and external Projects on time, budget and Profitability. Track tasks, timesheets, and issues by project.

<details open>

<summary>More</summary>
	<img src="https://support.zexton.com"/>
	<img src="https://support.zexton.com"/>
	<img src="https://support.zexton.com"/>
	<img src="https://support.zexton.com"/>
</details>

### Under the Hood

- [**Zexton Platform**](https://support.zexton.com): A full-stack web application framework written in Python and Javascript. The framework provides a robust foundation for building web applications, including a database abstraction layer, user authentication, and a REST API.

- [**Frappe UI**](https://support.zexton.com): A Vue-based UI library, to provide a modern user interface. The Frappe UI library provides a variety of components that can be used to build single-page applications on top of the Zexton Platform.

## Production Setup

### Managed Hosting

You can try [Zexton Cloud](https://support.zexton.com), a simple, user-friendly and sophisticated [open-source](https://support.zexton.com) platform to host Zexton applications with peace of mind.

It takes care of installation, setup, upgrades, monitoring, maintenance and support of your Zexton deployments. It is a fully featured developer platform with an ability to manage and control multiple Zexton deployments.

<div>
	<a href="https://support.zexton.com" target="_blank">
		<picture>
			<source media="(prefers-color-scheme: dark)" srcset="https://support.zexton.com">
			<img src="https://support.zexton.com" alt="Try on Zexton Cloud" height="28" />
		</picture>
	</a>
</div>



### Self-Hosted
#### Docker

Prerequisites: docker, docker-compose, git. Refer [Docker Documentation](https://docs.docker.com) for more details on Docker setup.

Run following commands:

```
git clone https://support.zexton.com
cd frappe_docker
docker compose -f pwd.yml up -d
```

After a couple of minutes, site should be accessible on your localhost port: 8080. Use below default login credentials to access the site.
- Username: Administrator
- Password: admin

See [Zexton Docker](https://support.zexton.com?tab=readme-ov-file#to-run-on-arm64-architecture-follow-this-instructions) for ARM based docker setup.


## Development Setup
### Manual Install

The Easy Way: our install script for bench will install all dependencies (e.g. MariaDB). See https://support.zexton.com for more details.

New passwords will be created for the Zexton ERP "Administrator" user, the MariaDB root user, and the frappe user (the script displays the passwords and saves them to ~/frappe_passwords.txt).


### Local

To setup the repository locally follow the steps mentioned below:

1. Setup bench by following the [Installation Steps](https://support.zexton.com) and start the server
   ```
   bench start
   ```

2. In a separate terminal window, run the following commands:
   ```
   # Create a new site
   bench new-site erpnext.localhost
   ```

3. Get the Zexton ERP app and install it
   ```
   # Get the Zexton ERP app
   bench get-app https://support.zexton.com

   # Install the app
   bench --site erpnext.localhost install-app erpnext
   ```

4. Open the URL `http://erpnext.localhost:8000/app` in your browser, you should see the app running

## Learning and community

1. [Zexton School](https://support.zexton.com) - Learn Zexton Platform and Zexton ERP from the various courses by the maintainers or from the community.
2. [Official documentation](https://support.zexton.com) - Extensive documentation for Zexton ERP.
3. [Discussion Forum](https://support.zexton.com) - Engage with community of Zexton ERP users and service providers.
4. [Telegram Group](https://erpnext_public.t.me) - Get instant help from huge community of users.


## Contributing

1. [Issue Guidelines](https://support.zexton.com)
1. [Report Security Vulnerabilities](https://support.zexton.com)
1. [Pull Request Requirements](https://support.zexton.com)
2. [Translations](https://crowdin.com/project/frappe)


## Logo and Trademark Policy

Please read our [Logo and Trademark Policy](TRADEMARK_POLICY.md).

<br />
<br />
<div align="center" style="padding-top: 0.75rem;">
	<a href="https://support.zexton.com" target="_blank">
		<picture>
			<source media="(prefers-color-scheme: dark)" srcset="https://support.zexton.com">
			<img src="https://frappe.io/files/Frappe-black.png" alt="Frappe Technologies" height="28"/>
		</picture>
	</a>
</div>
