export class ValidationError extends Error {
    constructor(message: string) {
        super(message);
        this.name = "ValidationError";
    }
}

type ValidationFn<T = any> = (a: unknown) => a is T;

const TO = (o: unknown) => typeof o

const validType = <T>(t: ReturnType<typeof TO>) => (obj: unknown): obj is T => typeof (obj) === t

export const isBoolean = validType<boolean>("boolean")
export const isBigint = validType<bigint>("bigint")
export const isFunction = validType<Function>("function")
export const isNumber = validType<number>("number")
export const isObject = validType<object>("object")
export const isString = validType<string>("string")
export const isSymbol = validType<symbol>("symbol")
export const isUndefined = validType<undefined>("undefined")
export const isArray = Array.isArray

export const isArrayOf = <T>(itemValid: ValidationFn<T>) => (obj: unknown) =>
    isArray(obj) && obj.every(itemValid)


export type Schema<
    T extends Record<string, any> = any
> = Record<keyof T, ValidationFn>

type SchemaObject<S> = S extends Schema<infer T> ? T : never;

export const isValid =
    <S extends Schema>(schema: S) =>
        (object: any): object is SchemaObject<S> =>
            Object.keys(schema).every(key => schema[key](object[key]))

export const readArray = (obj: unknown) => {
    if (!isArray(obj))
        throw new ValidationError("expected array")

    return obj
}
