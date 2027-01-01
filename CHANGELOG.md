# Changelog

## [1.1.0](https://github.com/samuelba/google-chat-standup-bot/compare/v1.0.1...v1.1.0) (2027-01-01)


### Bug Fixes

* adding a question fails on PostgreSQL 15 and newer (@samuelba) ([6bf1779](https://github.com/samuelba/google-chat-standup-bot/commit/6bf1779dc7439d6bd3cbbb5b31e78d9754472602))
* cache the Google certificates for the token verification (@samuelba) ([93d73d9](https://github.com/samuelba/google-chat-standup-bot/commit/93d73d9949db661f04ecb4a67673a15611d41830))
* do not log chat messages and standup answers (@samuelba) ([7d02b34](https://github.com/samuelba/google-chat-standup-bot/commit/7d02b345d93e1631490be9c0ad39bc74d02c492c))
* do not publish the PostgreSQL port (@samuelba) ([eb53c91](https://github.com/samuelba/google-chat-standup-bot/commit/eb53c91af8bfdcbb34ca0b1cc67daf04e5360ef1))
* do not send reminders to users without a team (@samuelba) ([40eac3a](https://github.com/samuelba/google-chat-standup-bot/commit/40eac3a6a888d09cd19a805890334e669ba1165a))
* handle unquoted CRON_TIME in the entrypoint (@samuelba) ([fdd09b7](https://github.com/samuelba/google-chat-standup-bot/commit/fdd09b7fadc605e97f807590904314840b374326))
* mount the Google credentials instead of copying them into the image (@samuelba) ([dfb13cd](https://github.com/samuelba/google-chat-standup-bot/commit/dfb13cde51398717ad15e399fa180a90d0f25280))
* only allow changing questions of the own team (@samuelba) ([5cefde5](https://github.com/samuelba/google-chat-standup-bot/commit/5cefde55186af09348e383e66474859ff806a135))
* return 401 when Google certificates cannot be fetched (@samuelba) ([db3b7c8](https://github.com/samuelba/google-chat-standup-bot/commit/db3b7c8146d758119c1f4ea4ce79c8ed85df9d5b))


### Continuous Integration

* add release-please (@samuelba) ([96a5afe](https://github.com/samuelba/google-chat-standup-bot/commit/96a5afe297e806d9ea768078323a1188a5378907))
