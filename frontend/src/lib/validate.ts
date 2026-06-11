export class ValidationError extends Error {
    constructor(message: string) {
        super(message);
        this.name = "ValidationError";
    }

    static from_object(expectedType: string, o: unknown) {
        return new ValidationError(`${JSON.stringify(o)} is not of type ${expectedType}`);
    }
}

type ValidationFn<T> = (a: unknown) => a is T;

export const isNumber = (o: unknown): o is number => {
    if (typeof o !== "number")
        throw ValidationError.from_object("number", o);
    return true
}
export const isString = (o: unknown): o is string => {
    if (typeof o !== "string")
        throw ValidationError.from_object("string", o);
    return true
}

export const isArray = <T>(itemValid: ValidationFn<T>) => (obj: unknown): obj is T[] => {
    if (!Array.isArray(obj))
        throw ValidationError.from_object("array", obj);
    return obj.every(itemValid);
}

export type Schema<T> = T extends object
    ? { [K in keyof T]: ValidationFn<T[K]> }
    : never;

export type Validates<F> = F extends ValidationFn<infer T> ? T : never;

export const isObj = <Schema extends Record<string, ValidationFn<unknown>>>(
    schema: Schema
): ValidationFn<{
    [key in keyof Schema]: Validates<Schema[key]>
}> => (object: unknown): object is { [key in keyof Schema]: Validates<Schema[key]> } => {
    if (typeof object !== "object" || object === null)
        throw ValidationError.from_object("object", object);

    const keys = Object.keys(schema);
    return keys.every((key) => {
        const fn = schema[key];
        // eslint-disable-next-line @typescript-eslint/no-explicit-any
        const val = (object as any)[key];
        return fn(val)
    })
}
