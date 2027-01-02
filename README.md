# Odoo Hour Limit

A custom Odoo module that limits the number of hours that can be logged. 

> Edit the description above to say exactly what the limit applies to (for example, timesheets per employee per day or per week).

## Compatibility

- Odoo version: `17.0` (change this to the version you built for)
- Depends on: `<list the modules from the depends key in __manifest__.py>`

## Installation

1. Clone the repository into your Odoo addons path:

   ```bash
   git clone https://github.com/hashim7559/Odoo_hour-limit.git
   ```

2. Add the folder to `addons_path` in your `odoo.conf`.
3. Restart the Odoo server.
4. Activate developer mode, go to **Apps**, click **Update Apps List**, then search for the module name and click **Install**.

## Configuration

> Describe where users set the limit, for example: **Settings → Timesheets → Hour Limit**.

## Usage

> Describe what happens when a user goes over the limit (error message, blocked save, warning, and so on).

## Running tests

```bash
./odoo-bin -c odoo.conf -d <database> -i hour_limit --test-enable --stop-after-init
```

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
