"use strict";
const fs=require("fs"), assert=require("assert");
const app=fs.readFileSync("assets/app.js","utf8");
const core=app.split("/* local-store:start */")[1].split("/* local-store:end */")[0];
const {localStoreDefault,localStoreParse,localProfileKey,localFavoritesOf,localToggleFavorite,localIsFavorite}=eval(core+";({localStoreDefault,localStoreParse,localProfileKey,localFavoritesOf,localToggleFavorite,localIsFavorite})");
// guest toggle + persist parse round-trip
let s=localStoreDefault();
assert.strictEqual(localToggleFavorite(s,"eviscerate-master-at-arms"),true);
assert.strictEqual(localIsFavorite(s,"eviscerate-master-at-arms"),true);
s=localStoreParse(JSON.stringify(s));
assert.deepStrictEqual(s.guestFavorites,["eviscerate-master-at-arms"]);
assert.strictEqual(localToggleFavorite(s,"eviscerate-master-at-arms"),false);
// profile isolation
s.profiles.jack={name:"Jack",salt:"x",hash:"sha256:abc",favorites:["radiance-shaman"]};
s.profiles.alt={name:"Alt",salt:"y",hash:"sha256:def",favorites:[]};
s.session="jack";
assert.strictEqual(localIsFavorite(s,"radiance-shaman"),true);
localToggleFavorite(s,"benevolence-chaos-executioner");
s.session="alt";
assert.strictEqual(localIsFavorite(s,"radiance-shaman"),false);
assert.strictEqual(localIsFavorite(s,"benevolence-chaos-executioner"),false);
s.session=null;
assert.deepStrictEqual(localFavoritesOf(s),[]);
// corrupt / stale session repair
assert.deepStrictEqual(localStoreParse("{bad"),localStoreDefault());
assert.strictEqual(localStoreParse('{"profiles":{},"session":"ghost","guestFavorites":[]}').session,null);
assert.strictEqual(localProfileKey("  Jack   Smith "),"jack smith");
// PIN never plain in code path: hash stored, no pin field
assert.ok(app.includes("crypto.subtle.digest"));
assert.ok(!/profiles\[key\]=\{[^}]*pin/.test(app));
console.log("local favorites logic OK");
