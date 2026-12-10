# Reference Artifacts and Deployments

Generated from pinned repository objects by `python3 scripts/reference_snapshot.py`. Snapshot date: **2026-12-11**. Use `--check` to compare the committed tables with those objects; `--repos` selects their checkout directory.

## Sources

| Repository | Revision |
|---|---|
| `zkproofport/circuits` | [f863434173489e402de18c70dedc6cef651b2dea](https://github.com/zkproofport/circuits/tree/f863434173489e402de18c70dedc6cef651b2dea) |
| `zkproofport/proofport-app-sdk` | [9f0d22fdf6ebefe2198d01460c81d38c8664a1f7](https://github.com/zkproofport/proofport-app-sdk/tree/9f0d22fdf6ebefe2198d01460c81d38c8664a1f7) |
| `masselabs/kproof` | [2d70dfc57f85876b97aba8042c9efcbcfb7acbe5](https://github.com/masselabs/kproof/tree/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5) |

All listed artifacts use **Noir 1.0.0 / Barretenberg 6.0.0**, UltraHonk with the EVM/Keccak transcript and zero knowledge enabled. Public field counts exclude proof-internal fields.

Compatibility is recorded against the pinned ZKProofport SDK's accepted verifier tables; KProof rows are cross-checked with its SDK VK, field count, verifier address and recorded Solidity source hash. These are source-record checks, not a new live-chain execution.

## Reference service configuration

Wallet OPRF proofs use TACEO's test network in staging/local. Production keys and network are awaiting configuration in the pinned ZKProofport app/core. Test-network proof types share a key and its basic endpoint does not enforce wallet request authentication. The intended deployed profile uses authenticated evaluation and a separate key per proof type; see [OPRF](nullifiers.md#wallet-oprf).

KProof's production and staging services both use GIWA Sepolia verifiers in the pinned release, with environment-specific issuer roots and status keys. Service environment and verification chain are separate settings. See [KProof SDK configuration](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/sdk/src/circuits.ts).

Existing Ethereum and Base mainnet ZKProofport deployments use superseded keys and are listed in the historical table below. Current reference proofs use the current rows, or off-chain verification with the listed VKs.

## CIP-1

| Variant | Package / ABI | Public fields | VK SHA-256 |
|---|---|---:|---|
| android | [coinbase_attestation_v2_android](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-attestation-v2-android/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-attestation-v2-android/target/coinbase_attestation_v2_android.json) | 133 | [`81e5fda30e8aeb076f7f2e24bdccbee1a268fa5fdbaf2689b5f7eaa8cd5248b8`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-attestation-v2-android/target/vk/vk) |
| android_factory | [coinbase_attestation_v2_android_factory](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-attestation-v2-android-factory/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-attestation-v2-android-factory/target/coinbase_attestation_v2_android_factory.json) | 133 | [`feeb0418e4541aee8e25952440584f4d804d37d5e799bda096dd5eebfd15a54e`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-attestation-v2-android-factory/target/vk/vk) |
| standard | [coinbase_attestation_v2](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-attestation-v2/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-attestation-v2/target/coinbase_attestation_v2.json) | 133 | [`2f94e0907a60230dd42de5ffff7ad689772b27a32e970e94b03c8963c9177ba5`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-attestation-v2/target/vk/vk) |

| Variant | Network | Chain ID | Verifier | Record |
|---|---|---:|---|---|
| android | Ethereum Sepolia | 11155111 | `0x6238395267684550b382291e9172470705a1a94a` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseAttestationV2Android.s.sol/11155111/run-latest.json) |
| android | Base Sepolia | 84532 | `0x551af332b494658ece6124c1a5c48202c0580e28` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseAttestationV2Android.s.sol/84532/run-latest.json) |
| android_factory | Ethereum Sepolia | 11155111 | `0xeaf299f32dfb1c33fdde7cd4a13fd61306d25b26` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseAttestationV2AndroidFactory.s.sol/11155111/run-latest.json) |
| android_factory | Base Sepolia | 84532 | `0xe0982a6ecffc0ef1bd43d1d8bfe8c5089f3ff5bd` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseAttestationV2AndroidFactory.s.sol/84532/run-latest.json) |
| standard | Ethereum Sepolia | 11155111 | `0x42972771718ef5096f884da45e53dd7fa54d4180` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseAttestationV2.s.sol/11155111/run-latest.json) |
| standard | Base Sepolia | 84532 | `0xe78fcdc7562ce3afceadaf29f4b8b96dc997c01a` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseAttestationV2.s.sol/84532/run-latest.json) |

## CIP-2

| Variant | Package / ABI | Public fields | VK SHA-256 |
|---|---|---:|---|
| android | [coinbase_country_attestation_v2_android](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-country-attestation-v2-android/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-country-attestation-v2-android/target/coinbase_country_attestation_v2_android.json) | 155 | [`328809a0a0b25b973688218ea48f9bf01ed896d322610328cd6d00ef601aeaeb`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-country-attestation-v2-android/target/vk/vk) |
| android_factory | [coinbase_country_attestation_v2_android_factory](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-country-attestation-v2-android-factory/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-country-attestation-v2-android-factory/target/coinbase_country_attestation_v2_android_factory.json) | 155 | [`571c5217ec8440d709adfe8ee26d4bf7d1dbd8dbf36ab5a33d0458979f8751d1`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-country-attestation-v2-android-factory/target/vk/vk) |
| standard | [coinbase_country_attestation_v2](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-country-attestation-v2/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-country-attestation-v2/target/coinbase_country_attestation_v2.json) | 155 | [`effbd7e08516cd97aa71a7c0feef73b50a7295c4a8efffbcb500177080fdeb82`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-country-attestation-v2/target/vk/vk) |

| Variant | Network | Chain ID | Verifier | Record |
|---|---|---:|---|---|
| android | Ethereum Sepolia | 11155111 | `0x1e34e8057809e76639da74e432ca481f0622fcc0` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseCountryAttestationV2Android.s.sol/11155111/run-latest.json) |
| android | Base Sepolia | 84532 | `0x8e86cc23c908792ad4f2eb1df9a485a518eeea0e` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseCountryAttestationV2Android.s.sol/84532/run-latest.json) |
| android_factory | Ethereum Sepolia | 11155111 | `0x4857ca327be7ea2b6c34aef6fbf38d13273b81b8` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseCountryAttestationV2AndroidFactory.s.sol/11155111/run-latest.json) |
| android_factory | Base Sepolia | 84532 | `0x26d4cfae6654c31d10d669c0ebc6428802adf9d0` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseCountryAttestationV2AndroidFactory.s.sol/84532/run-latest.json) |
| standard | Ethereum Sepolia | 11155111 | `0xbcc01efce38cda8f4ffed8eb5260810545ab0206` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseCountryAttestationV2.s.sol/11155111/run-latest.json) |
| standard | Base Sepolia | 84532 | `0xe88033179576869c8730160ecbfaa7e5b2c1a4a9` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseCountryAttestationV2.s.sol/84532/run-latest.json) |

## CIP-3

| Variant | Package / ABI | Public fields | VK SHA-256 |
|---|---|---:|---|
| android | [oidc_domain_attestation_android](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/oidc-domain-attestation-android/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/oidc-domain-attestation-android/target/oidc_domain_attestation_android.json) | 214 | [`a2901bac6e84fb4057bf69785c847dd3a2caa1e3abf6276df5c038d8b7a5bdbe`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/oidc-domain-attestation-android/target/vk/vk) |
| android_factory | [oidc_domain_attestation_android_factory](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/oidc-domain-attestation-android-factory/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/oidc-domain-attestation-android-factory/target/oidc_domain_attestation_android_factory.json) | 214 | [`2c89dbad40314bc04420a2a19cf365b46a4f93d3e147a0210e7d7efb02ce1992`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/oidc-domain-attestation-android-factory/target/vk/vk) |
| standard | [oidc_domain_attestation](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/oidc-domain-attestation/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/oidc-domain-attestation/target/oidc_domain_attestation.json) | 214 | [`ab05fcccc0fb471d06655dc6d7d325903b4b7d76e084abcaafd00e37b140b278`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/oidc-domain-attestation/target/vk/vk) |

| Variant | Network | Chain ID | Verifier | Record |
|---|---|---:|---|---|
| android | Ethereum Sepolia | 11155111 | `0x87e6096c71c7e3b987b544b5f036cb2da1fb81ba` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployOidcDomainAttestationAndroid.s.sol/11155111/run-latest.json) |
| android | Base Sepolia | 84532 | `0x31fea05b9fa197b591d66cff0fef5698e6a5d9c0` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployOidcDomainAttestationAndroid.s.sol/84532/run-latest.json) |
| android_factory | Ethereum Sepolia | 11155111 | `0x481533c79a668af14ba6880b2c5c0040f2b4a390` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployOidcDomainAttestationAndroidFactory.s.sol/11155111/run-latest.json) |
| android_factory | Base Sepolia | 84532 | `0xaef0af1b129035b6ceef40241fd75871d15a5f41` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployOidcDomainAttestationAndroidFactory.s.sol/84532/run-latest.json) |
| standard | Ethereum Sepolia | 11155111 | `0x4253eef617ee2d1fc4e551f448fbfdaaaeb9fc90` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployOidcDomainAttestation.s.sol/11155111/run-latest.json) |
| standard | Base Sepolia | 84532 | `0x14a2241b0a24679825befaaa562d4a204262d84f` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployOidcDomainAttestation.s.sol/84532/run-latest.json) |

## CIP-4

| Variant | Package / ABI | Public fields | VK SHA-256 |
|---|---|---:|---|
| android | [giwa_attestation_v2_android](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/giwa-attestation-v2-android/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/giwa-attestation-v2-android/target/giwa_attestation_v2_android.json) | 133 | [`97f856246cf5082c2cc826c8b526a9851f490c434c7af743f4b1e52ca7294bfd`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/giwa-attestation-v2-android/target/vk/vk) |
| android_factory | [giwa_attestation_v2_android_factory](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/giwa-attestation-v2-android-factory/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/giwa-attestation-v2-android-factory/target/giwa_attestation_v2_android_factory.json) | 133 | [`13abc6d055880898832e9f07c609f84b91d0a1c2f0398f28da21f47e40947813`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/giwa-attestation-v2-android-factory/target/vk/vk) |
| standard | [giwa_attestation_v2](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/giwa-attestation-v2/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/giwa-attestation-v2/target/giwa_attestation_v2.json) | 133 | [`bcf9ab9b6225d6cc1fb4afd34c76335ff34ccc6349e68f934764295f02792cd8`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/giwa-attestation-v2/target/vk/vk) |

| Variant | Network | Chain ID | Verifier | Record |
|---|---|---:|---|---|
| android | GIWA Sepolia | 91342 | `0x428074597be3d784535e40f9b1cdfe048af57f03` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployGiwaAttestationV2Android.s.sol/91342/run-latest.json) |
| android_factory | GIWA Sepolia | 91342 | `0x465fab030d82241bd95268704537a782b8109807` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployGiwaAttestationV2AndroidFactory.s.sol/91342/run-latest.json) |
| standard | GIWA Sepolia | 91342 | `0x55e7b9d9f2e9ac0080b668514ee01f15b686bfce` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployGiwaAttestationV2.s.sol/91342/run-latest.json) |

## CIP-5

| Variant | Package / ABI | Public fields | VK SHA-256 |
|---|---|---:|---|
| age | [mdl_kr_age](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/kr-age/src/main.nr) · [ABI](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/kr-age/target/mdl_kr_age.json) | 131 | [`bb8beb83f1a0bc6149e3a31222fd043713b616b0085223acb451dcd12383342d`](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/kr-age/target/vk/vk) |
| ownership | [mdl_kr_ownership](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/kr-ownership/src/main.nr) · [ABI](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/kr-ownership/target/mdl_kr_ownership.json) | 132 | [`9e0bf64ef7e8225818c6a1e8c96b9f55d44da329e122da802969f1689964ae34`](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/kr-ownership/target/vk/vk) |
| region | [mdl_kr_region](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/kr-region/src/main.nr) · [ABI](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/kr-region/target/mdl_kr_region.json) | 131 | [`40be0a59adf9970f1771227c9fa311b214b722655b65566d49bd0b8da31dec6f`](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/kr-region/target/vk/vk) |

| Variant | Network | Chain ID | Verifier | Record |
|---|---|---:|---|---|
| age | GIWA Sepolia | 91342 | `0x706c638844b71704c6599d7a5451dfc444ade00f` | [deployment](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/deployments/giwa-sepolia/mdl_kr_age.json) |
| ownership | GIWA Sepolia | 91342 | `0x17ed7935981ee1aa78fd56f792fed5feed8b367a` | [deployment](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/deployments/giwa-sepolia/mdl_kr_ownership.json) |
| region | GIWA Sepolia | 91342 | `0x75b568a3aad541e172312d0f2c24614a7055c9f6` | [deployment](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/deployments/giwa-sepolia/mdl_kr_region.json) |

## CIP-6

| Variant | Package / ABI | Public fields | VK SHA-256 |
|---|---|---:|---|
| standard | [human_passport_score](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/human-passport-score/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/human-passport-score/target/human_passport_score.json) | 135 | [`55c55d329e300044527914c5e14e571b4d40d85769a6735b36f8bd47f0065667`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/human-passport-score/target/vk/vk) |

| Variant | Network | Chain ID | Verifier | Record |
|---|---|---:|---|---|
| standard | Ethereum Sepolia | 11155111 | `0x9904a8d852ddeabf7d9c8cf7116609da8e39c2eb` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployHumanPassportScore.s.sol/11155111/run-latest.json) |
| standard | Base Sepolia | 84532 | `0x223e372553739678365486a3ded05310b5bcbc0c` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployHumanPassportScore.s.sol/84532/run-latest.json) |

## CIP-7

| Variant | Package / ABI | Public fields | VK SHA-256 |
|---|---|---:|---|
| body 1k | [zktls_notary_1k](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-notary-1k/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-notary-1k/target/zktls_notary_1k.json) | 132 | [`2e7d7f9fcfe7c8dee915f0df8a517d874f7187853309409c9b829a34c4d91a9d`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-notary-1k/target/vk/vk) |
| body 2k | [zktls_notary_2k](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-notary-2k/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-notary-2k/target/zktls_notary_2k.json) | 132 | [`3b3bfdf8715506f94229751d2ff4b95a833f398db8d2b0cf3d44ef9b0842ec15`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-notary-2k/target/vk/vk) |
| body 4k | [zktls_notary_4k](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-notary-4k/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-notary-4k/target/zktls_notary_4k.json) | 132 | [`1729d315b8b6a49040a2c875ed121671a37fb97580ca237dcbe0292ca55555c6`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-notary-4k/target/vk/vk) |
| header 2k | [zktls_secret_header_2k](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-secret-header-2k/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-secret-header-2k/target/zktls_secret_header_2k.json) | 32 | [`33f5ac35a6dac6d9d37bca78208c6d2bb85e71a7db1917f261abeab5f4ab0ac4`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-secret-header-2k/target/vk/vk) |
| header 512 | [zktls_secret_header_512](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-secret-header-512/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-secret-header-512/target/zktls_secret_header_512.json) | 32 | [`66a4a9fcf09704d1154b1d9d98aec0b234bca4932abc3faf0795b9cbb650c798`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-secret-header-512/target/vk/vk) |

Compiled reference artifacts and VKs are published; no EVM verifier deployment for these packages is recorded in this snapshot.

## OPRF request authentication

| Variant | Package / ABI | Public fields | VK SHA-256 |
|---|---|---:|---|
| request authentication | [oprf_request_auth](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/oprf-request-auth/src/main.nr) · [ABI](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/oprf-request-auth/target/oprf_request_auth.json) | 36 | [`e1ada3cccc5438183343f002db5a75caa2b9d63056737eea141f95c8f2a30455`](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/oprf-request-auth/target/vk/vk) |

Compiled reference artifacts and VKs are published; no EVM verifier deployment for these packages is recorded in this snapshot.

## Superseded deployments

These records remain useful for historical proofs. The current SDK excludes them from the current-profile verifier tables.

| CIP | Variant | Network | Previous verifier | Record |
|---|---|---|---|---|
| 1 | android | Ethereum | `0x099bacd621d896d9b7618d8e7ec330ae7867c117` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseAttestationV2Android.s.sol/1/run-latest.json) |
| 1 | android | Base | `0x836d8b0fd01bed4e34220ebcee6d63265951fbf9` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseAttestationV2Android.s.sol/8453/run-latest.json) |
| 1 | android_factory | Ethereum | `0x5798eee099da12eeb995ad6a09a8ab87c240b72b` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseAttestationV2AndroidFactory.s.sol/1/run-latest.json) |
| 1 | android_factory | Base | `0x87d9a66cacac95b2bc43bac8e610c59acb67c5e0` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseAttestationV2AndroidFactory.s.sol/8453/run-latest.json) |
| 1 | standard | Ethereum | `0x0e458610bd79893a0855c8f90ceded70cf7553b6` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseAttestationV2.s.sol/1/run-latest.json) |
| 1 | standard | Base | `0x6fc22d3576fb70457d1529b3f70f711a3cba7a7f` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseAttestationV2.s.sol/8453/run-latest.json) |
| 2 | android | Ethereum | `0xc0255ef1eb2a77e441a4745df9b61859e586ae83` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseCountryAttestationV2Android.s.sol/1/run-latest.json) |
| 2 | android | Base | `0xb57182062141f59ddbb98da73764ec1676689832` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseCountryAttestationV2Android.s.sol/8453/run-latest.json) |
| 2 | android_factory | Ethereum | `0xeab893ce6cc1e0d149fba880595038e48430a25e` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseCountryAttestationV2AndroidFactory.s.sol/1/run-latest.json) |
| 2 | android_factory | Base | `0x1f2975abd0711cf6b98084829e04712ee105d8f7` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseCountryAttestationV2AndroidFactory.s.sol/8453/run-latest.json) |
| 2 | standard | Ethereum | `0xcd23a61d194d3b00906c49457774cb7e207ccc7b` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseCountryAttestationV2.s.sol/1/run-latest.json) |
| 2 | standard | Base | `0x509dee10cc1578361b450fed7475ea3bd69c6e8d` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployCoinbaseCountryAttestationV2.s.sol/8453/run-latest.json) |
| 3 | android | Ethereum | `0x6f36db49fd28ae37475dbcf216ab5d700c6dbca0` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployOidcDomainAttestationAndroid.s.sol/1/run-latest.json) |
| 3 | android | Base | `0x3d99a36b39231bc35f6e840f18ac443bf5d229de` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployOidcDomainAttestationAndroid.s.sol/8453/run-latest.json) |
| 3 | android_factory | Ethereum | `0xe60947dd3b01586eb26e9cea647f059557ec2880` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployOidcDomainAttestationAndroidFactory.s.sol/1/run-latest.json) |
| 3 | android_factory | Base | `0x1b8e60db8b51015cdb1983f64c1210ac40d8f532` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployOidcDomainAttestationAndroidFactory.s.sol/8453/run-latest.json) |
| 3 | standard | Ethereum | `0xb07e18566db63bb0b4cb72896699e94faa078fcd` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployOidcDomainAttestation.s.sol/1/run-latest.json) |
| 3 | standard | Base | `0xf1aa88ad844bfd1dc552526a67f5980aad4e7f35` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployOidcDomainAttestation.s.sol/8453/run-latest.json) |
| 6 | standard | Ethereum | `0xbb8a7e058f86680ddcfe0df00e8f729ebcf27605` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployHumanPassportScore.s.sol/1/run-latest.json) |
| 6 | standard | Base | `0x2d055c42a2b0c1024ac4aa83b4995fc8fd45662e` | [deployment](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/broadcast/DeployHumanPassportScore.s.sol/8453/run-latest.json) |

## Updating this snapshot

Update the pinned revisions and package mapping in `scripts/reference_snapshot.py`, fetch those revisions into the three checkouts, then run the generator. Review changes to counts, keys, source hashes and deployment classification alongside the affected CIP profiles. The machine-readable [inventory](reference-artifacts.json) includes every public field's name, type and flattened offset.
